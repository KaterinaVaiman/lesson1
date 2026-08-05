"""CRUD tests for a student entity using SQLAlchemy ORM."""

from __future__ import annotations

from uuid import uuid4

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from database import Student


def make_student(prefix: str) -> Student:
    """Create unique test data so repeated runs never clash."""
    suffix = uuid4().hex
    return Student(
        id=str(uuid4()),
        name=f"{prefix} {suffix[:8]}",
        email=f"{suffix}@example.test",
    )


def remove_student(session: Session, student_id: str) -> None:
    """Delete test data through SQLAlchemy and commit the cleanup."""
    session.execute(delete(Student).where(Student.id == student_id))
    session.commit()


def test_add_student(db_session: Session) -> None:
    """A new student is saved and can be read from the database."""
    student = make_student("Added student")
    db_session.add(student)
    db_session.commit()

    try:
        saved_student = db_session.scalar(
            select(Student).where(Student.id == student.id)
        )
        assert saved_student is not None
        assert saved_student.name == student.name
        assert saved_student.email == student.email
    finally:
        remove_student(db_session, student.id)


def test_update_student(db_session: Session) -> None:
    """An existing student's name can be changed."""
    student = make_student("Original student")
    db_session.add(student)
    db_session.commit()
    updated_name = f"Updated student {uuid4().hex[:8]}"

    try:
        student.name = updated_name
        db_session.commit()
        db_session.expire_all()

        updated_student = db_session.scalar(
            select(Student).where(Student.id == student.id)
        )
        assert updated_student is not None
        assert updated_student.name == updated_name
    finally:
        remove_student(db_session, student.id)


def test_delete_student(db_session: Session) -> None:
    """A deleted student can no longer be found in the database."""
    student = make_student("Deleted student")
    db_session.add(student)
    db_session.commit()

    try:
        remove_student(db_session, student.id)
        deleted_student = db_session.scalar(
            select(Student).where(Student.id == student.id)
        )
        assert deleted_student is None
    finally:
        remove_student(db_session, student.id)
