from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.entity import LessonStatus


class LessonBaseDTO(BaseModel):

    topic: str = Field(min_length=1, max_length=255)

    start_time: datetime

    duration_minutes: int = Field(default=90, gt=0)

    group_id: int = Field(gt=0)


class CreateLessonDTO(LessonBaseDTO):
    pass


class UpdateLessonDTO(LessonBaseDTO):

    status: LessonStatus


class LessonDTO(LessonBaseDTO):

    id: int
    status: LessonStatus

    model_config = ConfigDict(from_attributes=True)