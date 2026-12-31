from datetime import date
from decimal import Decimal
from typing import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    field_validator,
    model_validator,
)


class ApplicationCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    company_name: str = Field(
        min_length=1,
        max_length=255
    )

    job_title: str = Field(
        min_length=1,
        max_length=255
    )

    location: str | None = Field(default=None, max_length=255)
    job_url: HttpUrl | None = None

    date_applied: date | None = None

    salary_min: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=12,
        decimal_places=2
    )

    salary_max: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=12,
        decimal_places=2
    )
    

    @field_validator("location", "job_url", mode="before")
    @classmethod
    def empty_string_to_none(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip() or None

        return value
    

    @model_validator(mode="after")
    def validate_salary_range(self) -> Self:
        if self.salary_min is not None and self.salary_max is not None:
            if self.salary_min > self.salary_max:
                raise ValueError(
                    "Minimum salary cannot exceed maximum salary"
                )

        return self