from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, EmailStr


class StudentBaseDTO(BaseModel):

    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)

    email: EmailStr
    phone: str | None = Field(default=None, max_length=30)

    english_level: Literal["A1", "A2", "B1", "B2", "C1", "C2"]

    group_id: int | None = Field(default=None, gt=0)


class CreateStudentDTO(StudentBaseDTO):
    pass


class UpdateStudentDTO(StudentBaseDTO):
    pass


class StudentDTO(StudentBaseDTO):

    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)