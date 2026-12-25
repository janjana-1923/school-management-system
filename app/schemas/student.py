from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator


class StudentFields(BaseModel):
    admission_number: str = Field(min_length=1, max_length=30)
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    date_of_birth: date
    gender: str | None = Field(default=None, max_length=30)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    address: str | None = Field(default=None, max_length=500)
    grade: str = Field(min_length=1, max_length=20)
    section: str | None = Field(default=None, max_length=20)
    enrollment_date: date
    is_active: bool = True


class StudentCreate(StudentFields):
    pass


class StudentUpdate(BaseModel):
    admission_number: str | None = Field(default=None, min_length=1, max_length=30)
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)
    date_of_birth: date | None = None
    gender: str | None = Field(default=None, max_length=30)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    address: str | None = Field(default=None, max_length=500)
    grade: str | None = Field(default=None, min_length=1, max_length=20)
    section: str | None = Field(default=None, max_length=20)
    enrollment_date: date | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def reject_null_required_fields(self) -> "StudentUpdate":
        required_fields = {
            "admission_number", "first_name", "last_name", "date_of_birth", "grade", "enrollment_date", "is_active"
        }
        for field in required_fields:
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self


class StudentRead(StudentFields):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
