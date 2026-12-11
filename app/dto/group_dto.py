from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator
)


class GroupBaseDTO(BaseModel):

    name: str = Field(min_length=1, max_length=100)

    english_level: Literal["A1", "A2", "B1", "B2", "C1", "C2"]

    lesson_type: Literal["GROUP", "INDIVIDUAL"]

    max_students: int = Field(default=8, gt=0)

    classroom: str | None = Field(default=None, max_length=30)

    teacher_id: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_group_size(self):

        if self.lesson_type == "INDIVIDUAL":
            if self.max_students != 1:
                raise ValueError(
                    "Индивидуальная группа должна содержать одно место"
                )

        return self


class CreateGroupDTO(GroupBaseDTO):
    pass


class UpdateGroupDTO(GroupBaseDTO):
    pass


class GroupDTO(GroupBaseDTO):

    id: int

    model_config = ConfigDict(from_attributes=True)