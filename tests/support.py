"""Shared helpers for the unit tests: temporary database and factories."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from student_management.models import Course, Student
from student_management.repository import JsonRepository


class RepositoryTestCase(unittest.TestCase):
    """Give every test its own temporary JSON database."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repository = JsonRepository(Path(self._tmp.name) / "db.json")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def make_student(self, student_id: str = "S001", **overrides) -> Student:
        values = dict(
            student_id=student_id,
            first_name="Ahmed",
            last_name="Salhi",
            email=f"{student_id.lower()}@univ-biskra.dz",
            program="Software Engineering",
            academic_year=4,
        )
        values.update(overrides)
        return Student(**values)

    def make_course(self, code: str = "GL301", **overrides) -> Course:
        values = dict(code=code, title="Software Architecture", credits=4, teacher="Ouaar Hanane")
        values.update(overrides)
        return Course(**values)
