"""按名家优先、存诗量降序选出核心语料子集，标记 chunks.is_core，不删任何数据。

用法：python scripts/select_core_corpus.py [--target-works N] [--out FILE]
先完整纳入主要名家的全部作品，再按存诗量降序补足其余诗人，直到达到目标数量。
跨过上限的那一位诗人按标题、作品 id 升序截断，其余入选诗人完整保留。
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"
DEFAULT_OUT = ROOT / "data" / "processed" / "core_subset_stats.json"
DEFAULT_TARGET_WORKS = 20_000
TOP_POETS = 20
PRIORITY_POETS = (
    "白居易",
    "杜甫",
    "李白",
    "元稹",
    "刘禹锡",
    "王维",
    "李商隐",
    "杜牧",
    "孟浩然",
    "王昌龄",
    "岑参",
    "高适",
    "韩愈",
    "柳宗元",
    "韦应物",
    "贾岛",
)
PLACEHOLDER_AUTHORS = frozenset(
    {"不详", "佚名", "无名氏", "缺名", "无名僧", "无名释", "无名鬼", "无名女鬼", "南唐失名僧"}
)
RULE_SUMMARY = (
    "候选为 poet_id 非空且正文非空的唐诗，不详、佚名等占位作者不参与。"
    "先按存诗量降序、作者名升序完整纳入主要名家的全部作品，"
    "再以同样顺序补足其余诗人，直到达到目标诗数。"
    "只有跨过目标数量的那一位诗人按标题、作品 id 升序截断，其余入选诗人完整保留。"
    "选中诗作的 work chunk 与这些诗人的 poet_bio chunk 标为 is_core，其余置为 false。"
)

sys.path.insert(0, str(BACKEND))

from sqlalchemy import func, select, update  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Chunk, Poet, Work  # noqa: E402

Row = tuple[uuid.UUID, uuid.UUID, str, str]


def select_core(
    rows: list[Row], target: int
) -> tuple[list[uuid.UUID], list[uuid.UUID], list[dict], dict | None]:
    """返回选中的诗、诗人、全部入选诗人排行，以及被截断的那位诗人。"""
    works_per_poet: Counter = Counter()
    name_of: dict[uuid.UUID, str] = {}
    works_of: dict[uuid.UUID, list[tuple[str, uuid.UUID]]] = defaultdict(list)
    for work_id, poet_id, title, poet_name in rows:
        works_per_poet[poet_id] += 1
        name_of[poet_id] = poet_name
        works_of[poet_id].append((title, work_id))

    def poet_key(poet_id: uuid.UUID) -> tuple:
        return (-works_per_poet[poet_id], name_of[poet_id], str(poet_id))

    priority_ids = [poet_id for poet_id in works_per_poet if name_of[poet_id] in PRIORITY_POETS]
    other_ids = [poet_id for poet_id in works_per_poet if name_of[poet_id] not in PRIORITY_POETS]
    poet_order = sorted(priority_ids, key=poet_key) + sorted(other_ids, key=poet_key)
    for poems in works_of.values():
        poems.sort(key=lambda item: (item[0], str(item[1])))

    work_ids: list[uuid.UUID] = []
    core_per_poet: Counter = Counter()
    truncated_id: uuid.UUID | None = None
    for poet_id in poet_order:
        room = target - len(work_ids)
        if room <= 0:
            break
        poems = works_of[poet_id]
        if len(poems) > room:
            poems = poems[:room]
            truncated_id = poet_id
        for _, work_id in poems:
            work_ids.append(work_id)
            core_per_poet[poet_id] += 1
        if truncated_id is not None:
            break

    poet_ids = [poet_id for poet_id in poet_order if poet_id in core_per_poet]
    ranking = [
        {
            "rank": index + 1,
            "poet_id": str(poet_id),
            "name": name_of[poet_id],
            "priority": name_of[poet_id] in PRIORITY_POETS,
            "works": works_per_poet[poet_id],
            "core_works": core_per_poet[poet_id],
            "fully_included": core_per_poet[poet_id] == works_per_poet[poet_id],
        }
        for index, poet_id in enumerate(poet_ids)
    ]
    truncated = next((item for item in ranking if item["poet_id"] == str(truncated_id)), None)
    return work_ids, poet_ids, ranking, truncated


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--target-works", type=int, default=DEFAULT_TARGET_WORKS, help="核心子集诗数上限"
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="统计 JSON 输出路径")
    args = parser.parse_args()
    if args.target_works <= 0:
        print("--target-works 必须为正整数", file=sys.stderr)
        return 1

    with SessionLocal() as db:
        rows = db.execute(
            select(Work.id, Work.poet_id, Work.title, Poet.name)
            .join(Poet, Poet.id == Work.poet_id)
            .join(Chunk, (Chunk.work_id == Work.id) & (Chunk.kind == "work"))
            .where(
                func.jsonb_array_length(Work.paragraphs) > 0,
                Poet.name.not_in(PLACEHOLDER_AUTHORS),
            )
            .distinct()
        ).all()
        if not rows:
            print("没有可选的诗：需要 poet_id 非空、正文非空且有 work chunk", file=sys.stderr)
            return 1

        present_names = {row.name for row in rows}
        missing = [name for name in PRIORITY_POETS if name not in present_names]
        if missing:
            print("主要名家在候选集中缺失：" + "、".join(missing), file=sys.stderr)
            return 1

        typed_rows = [tuple(row) for row in rows]
        work_ids, poet_ids, ranking, truncated = select_core(typed_rows, args.target_works)
        priority_rows = [item for item in ranking if item["priority"]]
        priority_works = sum(1 for *_, name in typed_rows if name in PRIORITY_POETS)
        selected_priority_poets = {item["poet_id"] for item in priority_rows}
        candidate_priority_poets = {
            str(poet_id) for _, poet_id, _, name in typed_rows if name in PRIORITY_POETS
        }
        priority_complete = priority_works <= args.target_works and (
            candidate_priority_poets == selected_priority_poets
            and all(item["fully_included"] for item in priority_rows)
        )
        if priority_works <= args.target_works and not priority_complete:
            print("主要名家未能完整纳入", file=sys.stderr)
            return 1

        try:
            db.execute(update(Chunk).values(is_core=False))
            db.execute(
                update(Chunk)
                .where(Chunk.kind == "work", Chunk.work_id.in_(work_ids))
                .values(is_core=True)
            )
            db.execute(
                update(Chunk)
                .where(Chunk.kind == "poet_bio", Chunk.poet_id.in_(poet_ids))
                .values(is_core=True)
            )
            db.commit()
        except Exception:
            db.rollback()
            raise

        def core_count(kind: str) -> int:
            return (
                db.scalar(
                    select(func.count())
                    .select_from(Chunk)
                    .where(Chunk.is_core.is_(True), Chunk.kind == kind)
                )
                or 0
            )

        core_work_chunks = core_count("work")
        core_bio_chunks = core_count("poet_bio")
        core_total_chunks = (
            db.scalar(select(func.count()).select_from(Chunk).where(Chunk.is_core.is_(True))) or 0
        )

    if core_work_chunks != len(work_ids):
        print(
            f"核对失败：is_core 的 work chunk {core_work_chunks} != 选中诗数 {len(work_ids)}",
            file=sys.stderr,
        )
        return 1

    by_works = sorted(ranking, key=lambda item: (-item["works"], item["name"], item["poet_id"]))
    report = {
        "rule": {
            "summary": RULE_SUMMARY,
            "target_works": args.target_works,
            "require_poet_id": True,
            "require_nonempty_body": True,
            "priority_poets": list(PRIORITY_POETS),
            "excluded_authors": sorted(PLACEHOLDER_AUTHORS),
            "poet_order": "priority poets by works desc, name asc; then others by works desc, name asc",
            "within_poet_order": "title asc, work id asc",
            "truncation": "only the poet crossing the target is cut; every earlier poet is kept whole",
        },
        "candidate_works": len(rows),
        "core_works": len(work_ids),
        "core_poets": len(poet_ids),
        "core_work_chunks": core_work_chunks,
        "core_bio_chunks": core_bio_chunks,
        "core_total_chunks": core_total_chunks,
        "priority_poet_works": sum(item["core_works"] for item in priority_rows),
        "priority_poets_fully_included": all(item["fully_included"] for item in priority_rows),
        "truncated_poet": truncated,
        "priority_poets": priority_rows,
        "top_poets": [
            {**item, "rank": index + 1} for index, item in enumerate(by_works[:TOP_POETS])
        ],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"候选诗 {len(rows)}，核心诗 {len(work_ids)}，涉及诗人 {len(poet_ids)}")
    priority_label = "全部完整保留" if priority_complete else "因目标数量被截断"
    print(f"主要名家入选 {sum(item['core_works'] for item in priority_rows)} 首，{priority_label}")
    print(f"is_core chunk {core_total_chunks}（诗 {core_work_chunks} + 作者简介 {core_bio_chunks}）")
    if truncated:
        print(f"截断诗人：{truncated['name']}（{truncated['core_works']}/{truncated['works']}）")
    print(f"统计：{args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
