from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.student import StudentCreate, StudentRead, StudentUpdate
from app.services.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Students"])
DbSession = Annotated[Session, Depends(get_db)]


def get_student_service(db: DbSession) -> StudentService:
    return StudentService(db)


StudentServiceDependency = Annotated[StudentService, Depends(get_student_service)]


@router.post("", response_model=StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, service: StudentServiceDependency) -> StudentRead:
    return service.create_student(payload)


@router.get("", response_model=list[StudentRead])
def list_students(
    service: StudentServiceDependency,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
) -> list[StudentRead]:
    return service.list_students(offset=offset, limit=limit)


@router.get("/{student_id}", response_model=StudentRead)
def get_student(student_id: UUID, service: StudentServiceDependency) -> StudentRead:
    return service.get_student(student_id)


@router.put("/{student_id}", response_model=StudentRead)
def replace_student(
    student_id: UUID, payload: StudentCreate, service: StudentServiceDependency
) -> StudentRead:
    return service.update_student(student_id, payload, partial=False)


@router.patch("/{student_id}", response_model=StudentRead)
def update_student(
    student_id: UUID, payload: StudentUpdate, service: StudentServiceDependency
) -> StudentRead:
    return service.update_student(student_id, payload, partial=True)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: UUID, service: StudentServiceDependency) -> Response:
    service.delete_student(student_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
