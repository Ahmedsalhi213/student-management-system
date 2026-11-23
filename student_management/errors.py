"""Business errors and validation helpers shared by every service."""

from __future__ import annotations

import re

EMAIL_PATTERN = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
STUDENT_ID_PATTERN = re.compile(r"^S\d{3,}$")
COURSE_CODE_PATTERN = re.compile(r"^[A-Z]{2,4}\d{3}$")

MIN_SCORE = 0.0
MAX_SCORE = 20.0


class DomainError(Exception):
    """Base class for all business errors."""


class ValidationError(DomainError):
    """Raised when an input value does not respect the business rules."""


class NotFoundError(DomainError):
    """Raised when a requested record does not exist."""


class DuplicateError(DomainError):
    """Raised when a unique field is reused (student id, e-mail, course code)."""


def require_text(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{field} must not be empty.")
    return value.strip()
