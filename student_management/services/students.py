"""Student registration and consultation (US01)."""

from __future__ import annotations

from typing import List

from ..errors import (
    EMAIL_PATTERN,
    STUDENT_ID_PATTERN,
    DuplicateError,
    NotFoundError,
    ValidationError,
    require_text,
)
from ..models import Student
from ..repository import JsonRepository


class StudentService:
    """Create, read and search students."""

    def __init__(self, repository: JsonRepository) -> None:
        self.repository = repository

    # ------------------------------------------------------------------ helpers
    def _load(self) -> List[Student]:
        return [Student.from_dict(row) for row in self.repository.read()["students"]]

    def _save(self, students: List[Student]) -> None:
        data = self.repository.read()
        data["students"] = [student.to_dict() for student in students]
        self.repository.write(data)

    @staticmethod
    def _validate(student: Student) -> None:
        if not STUDENT_ID_PATTERN.match(student.student_id or ""):
            raise ValidationError(
                "Student id must follow the pattern S001 (letter S followed by at least 3 digits)."
            )
        require_text(student.first_name, "First name")
        require_text(student.last_name, "Last name")
        if not EMAIL_PATTERN.match(student.email or ""):
            raise ValidationError(f"Invalid e-mail address: {student.email!r}.")
        require_text(student.program, "Program")
        if not 1 <= int(student.academic_year) <= 5:
            raise ValidationError("Academic year must be between 1 and 5.")

    # ------------------------------------------------------------------- create
    def add_student(self, student: Student) -> Student:
        self._validate(student)
        students = self._load()
        if any(existing.student_id == student.student_id for existing in students):
            raise DuplicateError(f"Student id {student.student_id} already exists.")
        if any(existing.email.lower() == student.email.lower() for existing in students):
            raise DuplicateError(f"E-mail {student.email} is already used by another student.")
        students.append(student)
        self._save(students)
        return student

    # ------------------------------------------------------------------- update
    def update_student(self, target_id: str, **changes: object) -> Student:
        allowed = {"first_name", "last_name", "email", "program", "academic_year"}
        unknown = set(changes) - allowed
        if unknown:
            raise ValidationError(f"Fields cannot be modified: {', '.join(sorted(unknown))}.")

        students = self._load()
        target = next((s for s in students if s.student_id == target_id), None)
        if target is None:
            raise NotFoundError(f"No student found with id {target_id}.")

        for field, value in changes.items():
            setattr(target, field, value)
        self._validate(target)

        for other in students:
            if other is not target and other.email.lower() == target.email.lower():
                raise DuplicateError(f"E-mail {target.email} is already used by another student.")

        self._save(students)
        return target

    # --------------------------------------------------------------------- read
    def get_student(self, student_id: str) -> Student:
        for student in self._load():
            if student.student_id == student_id:
                return student
        raise NotFoundError(f"No student found with id {student_id}.")

    def list_students(self) -> List[Student]:
        return sorted(self._load(), key=lambda s: s.student_id)

    def search(self, term: str) -> List[Student]:
        """Case-insensitive search on id, full name, e-mail and program."""
        needle = (term or "").strip().lower()
        if not needle:
            return []
        results = []
        for student in self._load():
            haystack = " ".join(
                [student.student_id, student.full_name, student.email, student.program]
            ).lower()
            if needle in haystack:
                results.append(student)
        return sorted(results, key=lambda s: s.student_id)
