"""US01 - register a student."""

from __future__ import annotations

import unittest

from student_management.errors import DuplicateError, ValidationError
from student_management.services.students import StudentService
from tests.support import RepositoryTestCase


class AddStudentTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.students = StudentService(self.repository)

    def test_register_student_persists_record(self):
        self.students.add_student(self.make_student())
        stored = self.students.get_student("S001")
        self.assertEqual(stored.full_name, "Ahmed Salhi")
        self.assertEqual(stored.email, "s001@univ-biskra.dz")

    def test_student_id_must_follow_pattern(self):
        with self.assertRaises(ValidationError):
            self.students.add_student(self.make_student(student_id="2026-01"))

    def test_email_must_be_valid(self):
        with self.assertRaises(ValidationError):
            self.students.add_student(self.make_student(email="ahmed.salhi"))

    def test_first_name_cannot_be_empty(self):
        with self.assertRaises(ValidationError):
            self.students.add_student(self.make_student(first_name="   "))

    def test_duplicate_student_id_is_rejected(self):
        self.students.add_student(self.make_student())
        with self.assertRaises(DuplicateError):
            self.students.add_student(self.make_student(email="other@univ-biskra.dz"))

    def test_duplicate_email_is_rejected(self):
        self.students.add_student(self.make_student())
        with self.assertRaises(DuplicateError):
            self.students.add_student(
                self.make_student(student_id="S002", email="S001@univ-biskra.dz")
            )

    def test_academic_year_must_be_between_1_and_5(self):
        with self.assertRaises(ValidationError):
            self.students.add_student(self.make_student(academic_year=0))


if __name__ == "__main__":
    unittest.main()
