"""US03 - record marks."""

from __future__ import annotations

import unittest

from student_management.errors import NotFoundError, ValidationError
from student_management.services.courses import CourseService
from student_management.services.grades import GradeService
from student_management.services.students import StudentService
from tests.support import RepositoryTestCase


class AddGradeTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.students = StudentService(self.repository)
        self.courses = CourseService(self.repository)
        self.grades = GradeService(self.repository)
        self.students.add_student(self.make_student())
        self.courses.add_course(self.make_course("GL301", title="Software Architecture"))
        self.courses.add_course(self.make_course("GL302", title="Databases", credits=5))

    def test_add_grade_updates_course_average(self):
        self.grades.add_grade("S001", "GL301", 14)
        self.grades.add_grade("S001", "GL301", 16)
        student = self.grades.add_grade("S001", "GL301", 15)
        self.assertEqual(student.course_averages["GL301"], 15.0)

    def test_general_average_uses_every_course(self):
        self.grades.add_grade("S001", "GL301", 12)
        student = self.grades.add_grade("S001", "GL302", 16)
        self.assertEqual(student.average, 14.0)

    def test_grade_is_persisted(self):
        self.grades.add_grade("S001", "GL301", 13)
        reloaded = StudentService(self.repository).get_student("S001")
        self.assertEqual(reloaded.grades["GL301"], [13.0])

    def test_score_out_of_range_is_rejected(self):
        with self.assertRaises(ValidationError):
            self.grades.add_grade("S001", "GL301", 25)

    def test_non_numeric_score_is_rejected(self):
        with self.assertRaises(ValidationError):
            self.grades.add_grade("S001", "GL301", "fourteen")

    def test_unknown_student_is_reported(self):
        with self.assertRaises(NotFoundError):
            self.grades.add_grade("S999", "GL301", 12)

    def test_unknown_course_is_reported(self):
        with self.assertRaises(NotFoundError):
            self.grades.add_grade("S001", "ZZ999", 12)


if __name__ == "__main__":
    unittest.main()
