from pydantic import BaseModel, ConfigDict, Field, EmailStr


class TeacherBaseDTO(BaseModel):

    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)

    email: EmailStr
    phone: str | None = Field(default=None, max_length=30)

    qualification: str | None = None

    experience_years: int = Field(default=0, ge=0)


class CreateTeacherDTO(TeacherBaseDTO):
    pass


class UpdateTeacherDTO(TeacherBaseDTO):
    pass


class TeacherDTO(TeacherBaseDTO):

    id: int

    model_config = ConfigDict(from_attributes=True)