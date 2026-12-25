from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.student import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentCreate, StudentUpdate


class StudentService:
    """Applies student business rules and coordinates persistence."""

    def __init__(self, session: Session) -> None:
        self.repository = StudentRepository(session)

    def create_student(self, payload: StudentCreate) -> Student:
        student = Student(**payload.model_dump())
        return self._save(lambda: self.repository.create(student))

    def get_student(self, student_id: UUID) -> Student:
        student = self.repository.get_by_id(student_id)
        if student is None:
            raise self._not_found()
        return student

    def list_students(self, offset: int = 0, limit: int = 50) -> list[Student]:
        return self.repository.list(offset=offset, limit=limit)

    def update_student(
        self, student_id: UUID, payload: StudentCreate | StudentUpdate, partial: bool
    ) -> Student:
        student = self.get_student(student_id)
        values = payload.model_dump(exclude_unset=partial)
        if partial and not values:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Provide at least one field to update")
        return self._save(lambda: self.repository.update(student, values))

    def delete_student(self, student_id: UUID) -> None:
        self.repository.delete(self.get_student(student_id))

    @staticmethod
    def _not_found() -> HTTPException:
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

    @staticmethod
    def _save(operation):
        try:
            return operation()
        except IntegrityError as error:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A student with this admission number already exists",
            ) from error
