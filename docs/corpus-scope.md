# 语料范围（已定）

垂直子域：**唐诗**。RAG 主库用 chinese-poetry 的全唐诗，来源、版本和许可见 [SOURCE.md](SOURCE.md)。

## RAG 主库

| 数据 | 文件 | 规模 | 入库方式 |
| --- | --- | --- | --- |
| 全唐诗 | `全唐诗/poet.tang.*.json`，共 58 个 | 57,607 首 | 每首诗一条 `work`，一首一个 chunk |
| 唐代作者 | `全唐诗/authors.tang.json` | 3,675 人 | 每位作者一条 `poet`，简介单独成一个 bio chunk |

原始数据是繁体。入库时先清洗、去重，再用 OpenCC 转简体，步骤和统计见 [SOURCE.md](SOURCE.md#处理)。

字段映射：

- 诗：`title` / `author` / `paragraphs` / `id` → `work`。`title`、`author`、`paragraphs` 存简体，`title_trad`、`author_trad`、`paragraphs_trad` 存清洗后的繁体原文。`paragraphs` 按行拼成正文；按繁体作者名关联 `poet`，同名多人时 `poet_id` 留空
- 作者：`name` / `desc` / `id` → `poet`。`name`、`desc` 存简体，`name_trad`、`desc_trad` 存繁体。`desc` 为空的作者只建 `poet` 记录，不产出 bio chunk
- chunk 的 `text` 用简体；正文为空的诗只保留 `work` 记录，不产出 chunk

一首一个 chunk 是因为唐诗普遍很短，再切会把一联拆散；检索命中后能直接引用整首诗和作者。

## 业务库表（ORM）

对应代码在 `backend/app/models/`，迁移在 `backend/migrations/versions/21ee30905463_corpus_and_users.py`。连接串见仓库根目录 `.env` 的 `DATABASE_URL`（默认连 Docker 容器 `hcqa-pg`）。

Alembic `upgrade head` 已执行；`scripts/load_corpus.py` 已把 JSONL 导入 `poets` / `works` / `chunks` 并核对通过（3,675 / 57,603 / 60,172）；`users` 已接通注册、登录与 `/api/me`。

| 表 | 主键 | 主要字段 | 说明 |
| --- | --- | --- | --- |
| `poets` | `id` UUID | `name` / `name_trad` / `desc` / `desc_trad` | 与 `poets.jsonl` 一一对应；`name` 有索引 |
| `works` | `id` UUID | `title` / `title_trad` / `author` / `author_trad` / `poet_id` / `paragraphs` / `paragraphs_trad` / `source_file` | 诗句数组用 JSONB；`poet_id` 可空（同名作者）；标题等用 Text |
| `chunks` | `chunk_id` Text | `kind`（`work` / `poet_bio`）/ `work_id` / `poet_id` / `text` / `is_core` | bio chunk 无 `work_id`；`kind` 有检查约束；`is_core` 标记核心检索子集 |
| `users` | `id` UUID | `username` / `password_hash` / `role` / `created_at` | 登录用，不在语料 JSONL 里 |

导入顺序应是 poets → works → chunks，以符合外键。导入后的目标条数与 [SOURCE.md](SOURCE.md#处理) 统计一致：作者 3,675、诗 57,603、chunk 60,172。

## 核心检索子集

全库保留。`scripts/select_core_corpus.py` 只把选中 chunk 的 `is_core` 标为 true，其余标为 false，默认 `--target-works 20000`。统计在 `data/processed/core_subset_stats.json`。

候选是 `poet_id` 非空且正文非空的诗，共 54,774 首。「不详」「佚名」「无名氏」「缺名」以及无名僧、无名释、无名鬼、无名女鬼、南唐失名僧不参与。

纳入顺序：

1. 先按存诗量降序、作者名升序，完整纳入白居易、杜甫、李白、元稹、刘禹锡、王维、李商隐、杜牧、孟浩然、王昌龄、岑参、高适、韩愈、柳宗元、韦应物、贾岛的全部作品，共 11,888 首。
2. 再按同样顺序补足其余诗人，直到 20,000 首。只有跨过上限的那一位按标题、作品 id 升序截断，其余入选诗人完整保留。当前截断的是皮日休（440/442）。

选中诗作的 `work` chunk，以及这些诗人的 `poet_bio` chunk，标为 `is_core = true`。当前结果是 31 位诗人、20,000 首诗、20,030 个 chunk（诗 20,000 + 简介 30）。

作者表里另有一条同名「韩愈」，只有 1 首诗、没有简介，也计进了 11,888。有简介的韩愈是 439 首。论文里的韩愈存诗量按 439 首写。简介 chunk 比诗人少 1，就是因为这条记录没有简介。

## 知识图谱

后续再做，不进当前主路径。从主库里挑 50–150 位名家建轻量子集，实体先限定「诗人 / 作品」，关系从作者字段直接得到，其余关系（交游、师承、地点）按需人工补。

## 不纳入

- 宋词、元曲及 chinese-poetry 里的其他子集，不写进主路径
- 现代注释、赏析、专著等有版权的文本

## 许可

诗文本身属于公有领域；chinese-poetry 的 JSON 整理按 MIT 许可使用。本项目仅用于非商业的教学和毕业设计，论文与系统界面里注明数据来源。
