"""Fixtures for SQLAlchemy database tests."""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from database import Base, build_engine


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    """Connect to the database configured outside the repository."""
    database_url = os.getenv("DATABASE_URL", "").strip()
    if not database_url:
        pytest.skip(
            "Set DATABASE_URL to the local PostgreSQL connection string."
        )

    database_engine = build_engine(database_url)
    Base.metadata.create_all(database_engine)
    yield database_engine
    Base.metadata.drop_all(database_engine)
    database_engine.dispose()


@pytest.fixture
def db_session(engine: Engine) -> Iterator[Session]:
    """Provide a fresh SQLAlchemy session for every test."""
    session_factory = sessionmaker(
        bind=engine,
        expire_on_commit=False,
    )
    session = session_factory()
    yield session
    session.rollback()
    session.close()
