from enum import Enum

from sqlalchemy import Enum as SQLEnum


class ApplicationStatus(str, Enum):
    SAVED = "saved"
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    REJECTED = "rejected"
    OFFER = "offer"
    WITHDRAWN = "withdrawn"


application_status_type = SQLEnum(
    ApplicationStatus,
    name="application_status",
    values_callable=lambda enum: [member.value for member in enum]
)