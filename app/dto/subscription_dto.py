from datetime import date
from decimal import Decimal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator
)

from app.entity import SubscriptionStatus


class SubscriptionBaseDTO(BaseModel):

    name: str = Field(min_length=1, max_length=100)

    price: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2
    )

    total_lessons: int = Field(gt=0)

    start_date: date
    end_date: date

    student_id: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_dates(self):

        if self.end_date < self.start_date:
            raise ValueError(
                "Дата окончания не может быть раньше даты начала"
            )

        return self


class CreateSubscriptionDTO(SubscriptionBaseDTO):
    pass


class UpdateSubscriptionDTO(SubscriptionBaseDTO):
    pass


class SubscriptionDTO(SubscriptionBaseDTO):

    id: int
    remaining_lessons: int
    status: SubscriptionStatus

    model_config = ConfigDict(from_attributes=True)