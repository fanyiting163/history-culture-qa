import uuid

from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Poet(Base):
    __tablename__ = "poets"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text, index=True)
    name_trad: Mapped[str] = mapped_column(Text)
    desc: Mapped[str] = mapped_column(Text, default="")
    desc_trad: Mapped[str] = mapped_column(Text, default="")


class Work(Base):
    __tablename__ = "works"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(Text)
    title_trad: Mapped[str] = mapped_column(Text)
    author: Mapped[str] = mapped_column(Text, index=True)
    author_trad: Mapped[str] = mapped_column(Text)
    poet_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("poets.id"), index=True)
    paragraphs: Mapped[list[str]] = mapped_column(JSONB)
    paragraphs_trad: Mapped[list[str]] = mapped_column(JSONB)
    source_file: Mapped[str] = mapped_column(Text)


class Chunk(Base):
    __tablename__ = "chunks"
    __table_args__ = (
        CheckConstraint(
            "kind in ('work', 'poet_bio', 'doc_chunk')",
            name="ck_chunks_kind",
        ),
    )

    chunk_id: Mapped[str] = mapped_column(Text, primary_key=True)
    kind: Mapped[str] = mapped_column(Text)
    work_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("works.id"), index=True)
    poet_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("poets.id"), index=True)
    document_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("documents.id", ondelete="CASCADE"), index=True
    )
    is_core: Mapped[bool] = mapped_column(default=False, server_default="false", index=True)
    text: Mapped[str] = mapped_column(Text)