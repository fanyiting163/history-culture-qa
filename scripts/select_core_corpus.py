"""按诗人存诗量选出核心语料子集，标记 chunks.is_core，不删任何数据。

用法：python scripts/select_core_corpus.py [--target-works N] [--max-per-poet M] [--out FILE]
诗人按存诗量降序、作者名升序排；同一诗人内按 title、id 排，每位诗人最多取前 M 首，
依次累计到 N 首为止，并带上这些诗人的作者简介。不详、无名氏等占位作者不参与。
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"
DEFAULT_OUT = ROOT / "data" / "processed" / "core_subset_stats.json"
DEFAULT_TARGET_WORKS = 20_000
DEFAULT_MAX_PER_POET = 200
TOP_POETS = 20
PLACEHOLDER_AUTHORS = frozenset(
    {"不详", "佚名", "无名氏", "缺名", "无名僧", "无名释", "无名鬼", "无名女鬼", "南唐失名僧"}
)

sys.path.insert(0, str(BACKEND))

from sqlalchemy import func, select, update  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Chunk, Poet, Work  # noqa: E402


def select_core(
    rows: list[tuple[uuid.UUID, uuid.UUID, str, str]], target: int, max_per_poet: int
) -> tuple[list[uuid.UUID], list[uuid.UUID], list[dict]]:
    """rows 为 (work_id, poet_id, title, poet_name)，返回选中的诗、诗人和诗人排行。"""
    works_per_poet = Counter(poet_id for _, poet_id, _, _ in rows)
    name_of = {poet_id: name for _, poet_id, _, name in rows}
    poet_order = sorted(
        works_per_poet, key=lambda p: (-works_per_poet[p], name_of[p], str(p))
    )
    rank = {poet_id: i for i, poet_id in enumerate(poet_order)}
    ordered = sorted(rows, key=lambda r: (rank[r[1]], r[2], str(r[0])))

    taken: Counter = Counter()
    work_ids = []
    for work_id, poet_id, _, _ in ordered:
        if len(work_ids) == target:
            break
        if taken[poet_id] < max_per_poet:
            taken[poet_id] += 1
            work_ids.append(work_id)
    core_per_poet = taken
    poet_ids = [p for p in poet_order if p in core_per_poet]
    ranking = [
        {
            "rank": i + 1,
            "poet_id": str(p),
            "name": name_of[p],
            "works": works_per_poet[p],
            "core_works": core_per_poet[p],
        }
        for i, p in enumerate(poet_ids)
    ]
    return work_ids, poet_ids, ranking


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--target-works", type=int, default=DEFAULT_TARGET_WORKS, help="核心子集诗数上限"
    )
    parser.add_argument(
        "--max-per-poet", type=int, default=DEFAULT_MAX_PER_POET, help="单个诗人最多入选诗数"
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="统计 JSON 输出路径")
    args = parser.parse_args()
    if args.target_works <= 0 or args.max_per_poet <= 0:
        print("--target-works 和 --max-per-poet 必须为正整数", file=sys.stderr)
        return 1

    with SessionLocal() as db:
        rows = db.execute(
            select(Work.id, Work.poet_id, Work.title, Poet.name)
            .join(Poet, Poet.id == Work.poet_id)
            .join(Chunk, (Chunk.work_id == Work.id) & (Chunk.kind == "work"))
            .where(Poet.name.not_in(PLACEHOLDER_AUTHORS))
            .distinct()
        ).all()
        if not rows:
            print("没有可选的诗：需要 poet_id 非空且有 work chunk", file=sys.stderr)
            return 1

        work_ids, poet_ids, ranking = select_core(
            [tuple(r) for r in rows], args.target_works, args.max_per_poet
        )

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
            db.scalar(select(func.count()).select_from(Chunk).where(Chunk.is_core.is_(True)))
            or 0
        )

    if core_work_chunks != len(work_ids):
        print(
            f"核对失败：is_core 的 work chunk {core_work_chunks} != 选中诗数 {len(work_ids)}",
            file=sys.stderr,
        )
        return 1

    report = {
        "target_works": args.target_works,
        "max_per_poet": args.max_per_poet,
        "excluded_authors": sorted(PLACEHOLDER_AUTHORS),
        "candidate_works": len(rows),
        "core_works": len(work_ids),
        "core_poets": len(poet_ids),
        "core_work_chunks": core_work_chunks,
        "core_bio_chunks": core_bio_chunks,
        "core_total_chunks": core_total_chunks,
        "ordering": "poet works desc, poet name asc; within poet title asc, work id asc",
        "top_poets": ranking[:TOP_POETS],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"候选诗 {len(rows)}，核心诗 {len(work_ids)}，涉及诗人 {len(poet_ids)}")
    print(
        f"is_core chunk {core_total_chunks}（诗 {core_work_chunks} + 作者简介 {core_bio_chunks}）"
    )
    print(f"统计：{args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
