"""把 data/processed 下三份 JSONL 导入 PostgreSQL 的 poets / works / chunks。

用法：python scripts/load_corpus.py [--processed DIR] [--recreate]
导入前对照 ingest_stats.json；导入后从数据库再核对一遍。
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"
DEFAULT_PROCESSED = ROOT / "data" / "processed"
BATCH = 1000

sys.path.insert(0, str(BACKEND))

from sqlalchemy import func, insert, select, text  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Chunk, Poet, Work  # noqa: E402


def read_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def as_uuid(value: str | None) -> uuid.UUID | None:
    if value is None or value == "":
        return None
    return uuid.UUID(value)


def prepare_poets(rows: list[dict]) -> list[dict]:
    return [
        {
            "id": as_uuid(r["id"]),
            "name": r["name"],
            "name_trad": r["name_trad"],
            "desc": r.get("desc") or "",
            "desc_trad": r.get("desc_trad") or "",
        }
        for r in rows
    ]


def prepare_works(rows: list[dict]) -> list[dict]:
    return [
        {
            "id": as_uuid(r["id"]),
            "title": r["title"],
            "title_trad": r["title_trad"],
            "author": r["author"],
            "author_trad": r["author_trad"],
            "poet_id": as_uuid(r.get("poet_id")),
            "paragraphs": r["paragraphs"],
            "paragraphs_trad": r["paragraphs_trad"],
            "source_file": r["source_file"],
        }
        for r in rows
    ]


def prepare_chunks(rows: list[dict]) -> list[dict]:
    return [
        {
            "chunk_id": r["chunk_id"],
            "kind": r["kind"],
            "work_id": as_uuid(r.get("work_id")),
            "poet_id": as_uuid(r.get("poet_id")),
            "text": r["text"],
        }
        for r in rows
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--processed", type=Path, default=DEFAULT_PROCESSED, help="JSONL 目录")
    parser.add_argument("--recreate", action="store_true", help="清空语料三表后重新导入，不动 users")
    args = parser.parse_args()

    stats_path = args.processed / "ingest_stats.json"
    poets_path = args.processed / "poets.jsonl"
    works_path = args.processed / "works.jsonl"
    chunks_path = args.processed / "chunks.jsonl"
    for path in (stats_path, poets_path, works_path, chunks_path):
        if not path.exists():
            print(f"找不到文件：{path}", file=sys.stderr)
            return 1

    stats = json.loads(stats_path.read_text(encoding="utf-8"))
    want_poets = stats["output"]["poets"]
    want_works = stats["output"]["works"]
    want_work_chunks = stats["output"]["work_chunks"]
    want_bio_chunks = stats["output"]["bio_chunks"]
    want_chunks = want_work_chunks + want_bio_chunks
    want_null_poet = stats["linking"]["author_unknown"] + stats["linking"]["author_ambiguous"]

    raw_poets = read_jsonl(poets_path)
    raw_works = read_jsonl(works_path)
    raw_chunks = read_jsonl(chunks_path)

    problems = []
    if len(raw_poets) != want_poets:
        problems.append(f"poets.jsonl 行数 {len(raw_poets)} != output.poets {want_poets}")
    if len(raw_works) != want_works:
        problems.append(f"works.jsonl 行数 {len(raw_works)} != output.works {want_works}")
    if len(raw_chunks) != want_chunks:
        problems.append(
            f"chunks.jsonl 行数 {len(raw_chunks)} != work_chunks+bio_chunks {want_chunks}"
        )
    if problems:
        print("与 ingest_stats.json 不一致，未写入数据库：\n  " + "\n  ".join(problems), file=sys.stderr)
        return 1

    poets = prepare_poets(raw_poets)
    works = prepare_works(raw_works)
    chunks = prepare_chunks(raw_chunks)

    with SessionLocal() as db:
        existing = db.scalar(select(func.count()).select_from(Poet)) or 0
        if existing and not args.recreate:
            print("语料表已有数据，要重新导入请加 --recreate", file=sys.stderr)
            return 1

        try:
            if args.recreate:
                db.execute(text("TRUNCATE chunks, works, poets"))
            for model, rows in ((Poet, poets), (Work, works), (Chunk, chunks)):
                for start in range(0, len(rows), BATCH):
                    db.execute(insert(model), rows[start : start + BATCH])
            db.commit()
        except Exception:
            db.rollback()
            raise

        got_poets = db.scalar(select(func.count()).select_from(Poet)) or 0
        got_works = db.scalar(select(func.count()).select_from(Work)) or 0
        got_chunks = db.scalar(select(func.count()).select_from(Chunk)) or 0
        got_work_chunks = (
            db.scalar(select(func.count()).select_from(Chunk).where(Chunk.kind == "work")) or 0
        )
        got_bio_chunks = (
            db.scalar(select(func.count()).select_from(Chunk).where(Chunk.kind == "poet_bio")) or 0
        )
        got_null_poet = (
            db.scalar(select(func.count()).select_from(Work).where(Work.poet_id.is_(None))) or 0
        )

    checks = [
        ("poets", got_poets, want_poets),
        ("works", got_works, want_works),
        ("chunks", got_chunks, want_chunks),
        ("kind=work", got_work_chunks, want_work_chunks),
        ("kind=poet_bio", got_bio_chunks, want_bio_chunks),
        ("works.poet_id IS NULL", got_null_poet, want_null_poet),
    ]
    failed = [f"{label} 实际 {got} != 期望 {want}" for label, got, want in checks if got != want]
    if failed:
        print("导入后核对失败：\n  " + "\n  ".join(failed), file=sys.stderr)
        return 1

    print(f"poets {got_poets}，works {got_works}，chunks {got_chunks}")
    print(f"chunk kind：work {got_work_chunks}，poet_bio {got_bio_chunks}")
    print(f"poet_id 为空的诗 {got_null_poet}")
    print("核对通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
