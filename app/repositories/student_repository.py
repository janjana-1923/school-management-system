from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.student import Student


class StudentRepository:
    """Encapsulates student persistence operations."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, student: Student) -> Student:
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)
        return student

    def get_by_id(self, student_id: UUID) -> Student | None:
        return self.session.get(Student, student_id)

    def list(self, offset: int = 0, limit: int = 50) -> list[Student]:
        statement = select(Student).order_by(Student.last_name, Student.first_name).offset(offset).limit(limit)
        return list(self.session.scalars(statement).all())

    def update(self, student: Student, values: dict[str, object]) -> Student:
        for field, value in values.items():
            setattr(student, field, value)
        self.session.commit()
        self.session.refresh(student)
        return student

    def delete(self, student: Student) -> None:
        self.session.delete(student)
        self.session.commit()
