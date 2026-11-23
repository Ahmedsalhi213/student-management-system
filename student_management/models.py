"""Domain models of the Student Management System."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

PASSING_AVERAGE = 10.0


@dataclass
class Student:
    """A student enrolled at the university."""

    student_id: str
    first_name: str
    last_name: str
    email: str
    program: str = "Software Engineering"
    academic_year: int = 4
    # course code -> list of marks (each mark is out of 20)
    grades: Dict[str, List[float]] = field(default_factory=dict)

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def add_grade(self, course_code: str, score: float) -> None:
        """Record one mark for the given course."""
        self.grades.setdefault(course_code, []).append(float(score))

    @property
    def course_averages(self) -> Dict[str, float]:
        """Average mark per course, rounded to two decimals."""
        result: Dict[str, float] = {}
        for code, scores in self.grades.items():
            if scores:
                result[code] = round(sum(scores) / len(scores), 2)
        return result

    @property
    def average(self) -> float:
        """General average over all courses (0 when no grade is recorded)."""
        averages = list(self.course_averages.values())
        if not averages:
            return 0.0
        return round(sum(averages) / len(averages), 2)

    @property
    def is_admitted(self) -> bool:
        return self.average >= PASSING_AVERAGE

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "program": self.program,
            "academic_year": self.academic_year,
            "grades": self.grades,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(
            student_id=data["student_id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            program=data.get("program", "Software Engineering"),
            academic_year=int(data.get("academic_year", 4)),
            grades={code: list(scores) for code, scores in data.get("grades", {}).items()},
        )


@dataclass
class Course:
    """A course taught during the semester."""

    code: str
    title: str
    credits: int = 4
    teacher: str = ""

    def to_dict(self) -> dict:
        return {
            "code": self.code,
            "title": self.title,
            "credits": self.credits,
            "teacher": self.teacher,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Course":
        return cls(
            code=data["code"],
            title=data["title"],
            credits=int(data.get("credits", 4)),
            teacher=data.get("teacher", ""),
        )
