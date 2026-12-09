"""US02 - modify student information."""

from __future__ import annotations

import unittest

from student_management.errors import DuplicateError, NotFoundError, ValidationError
from student_management.services.students import StudentService
from tests.support import RepositoryTestCase


class UpdateStudentTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.students = StudentService(self.repository)
        self.students.add_student(self.make_student())

    def test_update_email_and_program(self):
        updated = self.students.update_student(
            "S001", email="ahmed.salhi@univ-biskra.dz", program="Data Science"
        )
        self.assertEqual(updated.email, "ahmed.salhi@univ-biskra.dz")
        self.assertEqual(updated.program, "Data Science")

    def test_update_unknown_student_raises(self):
        with self.assertRaises(NotFoundError):
            self.students.update_student("S999", program="Data Science")

    def test_update_with_invalid_email_keeps_previous_value(self):
        with self.assertRaises(ValidationError):
            self.students.update_student("S001", email="not-an-email")
        self.assertEqual(self.students.get_student("S001").email, "s001@univ-biskra.dz")

    def test_duplicate_email_on_update_is_rejected(self):
        self.students.add_student(
            self.make_student("S002", email="nadia.benali@univ-biskra.dz")
        )
        with self.assertRaises(DuplicateError):
            self.students.update_student("S002", email="s001@univ-biskra.dz")

    def test_cannot_update_immutable_field(self):
        with self.assertRaises(ValidationError):
            self.students.update_student("S001", student_id="S777")


if __name__ == "__main__":
    unittest.main()
