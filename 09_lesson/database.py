"""Database model and engine helpers for lesson 9 tests."""

from __future__ import annotations

from sqlalchemy import String, create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.pool import StaticPool


class Base(DeclarativeBase):
    """Base class for SQLAlchemy ORM models."""


class Student(Base):
    """A dedicated test entity that does not modify course tables."""

    __tablename__ = "skypro_lesson9_students"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
    )


def build_engine(database_url: str) -> Engine:
    """Create an engine for PostgreSQL or an isolated test database."""
    options: dict = {"pool_pre_ping": True}
    if database_url.startswith("sqlite"):
        options.update(
            {
                "connect_args": {"check_same_thread": False},
                "poolclass": StaticPool,
            }
        )
    return create_engine(database_url, **options)
