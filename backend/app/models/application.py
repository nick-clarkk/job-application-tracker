from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Text,
    func
)
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.note import Note


class ApplicationStatus(str, Enum):
    SAVED = "saved"
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    REJECTED = "rejected"
    OFFER = "offer"
    WITHDRAWN = "withdrawn"

class Application(Base):
    __tablename__ = "applications"

    __table_args__ = (
        CheckConstraint(
            "salary_min >= 0",
            name="ck_applications_salary_min_nonnegative"
        ),
        CheckConstraint(
            "salary_max >= 0",
            name="ck_applications_salary_max_nonnegative"
        ),
        CheckConstraint(
            "salary_min <= salary_max",
            name="ck_applications_salary_range"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    company_name: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    job_title: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    location: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    job_url: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    date_applied: Mapped[date | None] = mapped_column(
        Date, nullable=True
    )

    salary_min: Mapped[Decimal | None] = mapped_column(
        Numeric(precision=12, scale=2), nullable=True
    )

    salary_max: Mapped[Decimal | None] = mapped_column(
        Numeric(precision=12, scale=2), nullable=True
    )

    status: Mapped[ApplicationStatus] = mapped_column(
        SQLEnum(
            ApplicationStatus,
            name="application_status",
            values_callable=lambda enum: [member.value for member in enum]
        ),
        nullable=False,
        server_default=ApplicationStatus.SAVED.value
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="applications"
    )

    notes: Mapped[list["Note"]] = relationship(
        back_populates="application",
        cascade="all, delete-orphan"
    )