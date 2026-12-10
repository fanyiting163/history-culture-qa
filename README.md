# 历史文化智能问答系统

基于 RAG 与知识图谱的毕设项目。当前进度：语料已清洗成 JSONL；PostgreSQL（Docker `hcqa-pg`）已完成阶段 2 建表并导入全量源库（poets 3,675 / works 57,603 / chunks 60,172）；已通过 `scripts/select_core_corpus.py` 标记核心检索子集（20,000 首诗、31 位诗人、20,030 个 `is_core=true` chunk，其中指定名家 11,888 首完整保留）；注册、登录、JWT 鉴权（`/api/me`）与前端登录页已接通。下一步构建 Chroma + BM25 索引并接通流式问答（当前问答、文档上传与图谱仍返回 501）。

## 语料

垂直子域是**唐诗**，详见 [docs/corpus-scope.md](docs/corpus-scope.md)，来源与许可见 [docs/SOURCE.md](docs/SOURCE.md)。

- RAG 主库：[chinese-poetry](https://github.com/chinese-poetry/chinese-poetry) commit `b8594f81`。只读 `全唐诗/poet.tang.*.json`（58 个，57,607 首）和 `全唐诗/authors.tang.json`（3,675 人）。同目录里的宋诗，以及仓库里的宋词、元曲等其他子集不入库
- 入库：先清洗，再按繁体的作者、标题、正文去掉完全重复，最后用 OpenCC 转成简体。`title`、`author`、`paragraphs`、`name`、`desc` 是简体，对应的 `*_trad` 保留繁体原文。按 `b8594f81` 处理后是 57,603 首；正文为空的诗不产生 chunk。字段和统计见 [docs/SOURCE.md](docs/SOURCE.md)
- 业务库表：`poets` / `works` / `chunks`（语料，含 `is_core` 与 `document_id` 扩展）、`users`（登录）、`conversations` / `messages`（会话与消息）、`documents`（扩展文档），ORM 在 `backend/app/models/`，迁移在 `backend/migrations/`。语料三表已用 `scripts/load_corpus.py` 导入并核对通过；核心检索子集已用 `scripts/select_core_corpus.py` 标记（20,000 首诗、31 位诗人、20,030 个 chunk，指定名家 11,888 首完整保留，统计见 `data/processed/core_subset_stats.json`）
- 图谱：后续再做，取约 50–150 位名家的轻量子集
- 许可：诗文公有领域，JSON 整理 MIT，非商业教学使用

## 目录

- `frontend/`：Vue 3 + TypeScript + Vite + Pinia + Element Plus
- `backend/`：FastAPI。路由按认证、知识库、问答、图谱、反馈、管理拆开；`app/db.py`、`app/models/` 与 Alembic（`migrations/`）已接 PostgreSQL
- `docs/`：语料范围、数据来源与业务表字段说明
- `scripts/`：`ingest_tang.py` 生成 JSONL 与 `ingest_stats.json`；`load_corpus.py` 把三份 JSONL 导入 PostgreSQL；`select_core_corpus.py` 标记 `chunks.is_core` 并输出 `core_subset_stats.json`。转换依赖见 `scripts/requirements.txt`
- `data/`：本地数据目录，`raw/` 和 `processed/` 不进仓库

## 日常启动前后端

环境已配好、Docker Desktop 已打开（`hcqa-pg` 运行中）时，在仓库根目录开两个终端分别执行：

**终端 1：启动后端（端口 8000）**

```powershell
cd backend
.\.venv\Scripts\uvicorn.exe app.main:app --reload --port 8000
```

**终端 2：启动前端（端口 5173）**

```powershell
cd frontend
npm run dev
```

打开 <http://localhost:5173>（默认进入 `/login`，登录成功后跳转 `/chat`）；后端健康检查 <http://127.0.0.1:8000/api/health>，接口文档 <http://127.0.0.1:8000/docs>。

## 本地初始化（首次配置）

### 1. PostgreSQL（Docker）

本机用 Docker Desktop 跑 PostgreSQL 17，容器名 `hcqa-pg`，数据卷 `hcqa-pgdata`。`docker.exe` 若不在 PATH，先执行：

```powershell
$env:Path += ";C:\Program Files\Docker\Docker\resources\bin"
```

首次创建：

```powershell
docker run -d --name hcqa-pg `
  -e POSTGRES_USER=hcqa -e POSTGRES_PASSWORD=hcqa -e POSTGRES_DB=hcqa `
  -p 5432:5432 -v hcqa-pgdata:/var/lib/postgresql/data `
  --restart unless-stopped postgres:17
```

之后只要 Docker Desktop 在跑，容器会自动起来；也可手动 `docker start hcqa-pg`。验证：

```powershell
docker exec hcqa-pg psql -U hcqa -d hcqa -c "select version();"
```

Navicat 连接：主机 `localhost`，端口 `5432`，用户和密码都是 `hcqa`。

### 2. 环境变量

复制 [.env.example](.env.example) 为仓库根目录的 `.env`，填入 `JWT_SECRET`（可用下面命令生成）。后端从根目录读配置，不要把 `.env` 放进 `backend/`。

```powershell
.\backend\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(48))"
```

### 3. 后端与建表

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
.\.venv\Scripts\alembic.exe upgrade head
uvicorn app.main:app --reload --port 8000
```

健康检查：<http://127.0.0.1:8000/api/health>

换机或重建库后执行 `alembic upgrade head`。可用下面命令确认表：

```powershell
docker exec hcqa-pg psql -U hcqa -d hcqa -c "\dt"
```

应能看到 `alembic_version`、`chunks`、`conversations`、`documents`、`messages`、`poets`、`users`、`works` 共 8 张表。

### 4. 前端

另开一个终端：

```powershell
cd frontend
npm install
npm run dev
```

打开 <http://localhost:5173>（默认进入 `/login`，登录成功后跳转 `/chat`）。开发服务器把 `/api` 代理到 `8000`。

### 5. 语料 JSONL 与导入

按 [docs/SOURCE.md](docs/SOURCE.md) 拉到 `data/raw/chinese-poetry` 后，在仓库根目录执行。OpenCC 不在后端依赖里，要单独装：

```powershell
.\backend\.venv\Scripts\python.exe -m pip install -r scripts/requirements.txt
.\backend\.venv\Scripts\python.exe scripts/ingest_tang.py
.\backend\.venv\Scripts\python.exe scripts/load_corpus.py
.\backend\.venv\Scripts\python.exe scripts/select_core_corpus.py
```

表里已有语料、需要重导时加 `--recreate`（只清空 `chunks` / `works` / `poets`，不动 `users`）。导入后全量源库行数应为 poets 3,675、works 57,603、chunks 60,172。`select_core_corpus.py` 不删数据，只更新 `chunks.is_core`；结果写在 `data/processed/core_subset_stats.json`（当前为 20,000 首诗、31 位诗人、20,030 个 `is_core=true` chunk，指定名家 11,888 首完整保留）。规则见 [docs/corpus-scope.md](docs/corpus-scope.md#核心检索子集)。

## 这一阶段还没有的能力

- 文档上传、切分、向量库
- 流式问答
- 图谱查询

对应接口已经挂上，调用会返回 501，避免看起来像已经可用。
