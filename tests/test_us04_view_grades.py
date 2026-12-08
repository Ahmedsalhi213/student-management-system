"""US04 - view grades and transcript."""

from __future__ import annotations

import unittest

from student_management.errors import NotFoundError
from student_management.services.courses import CourseService
from student_management.services.grades import GradeService
from student_management.services.students import StudentService
from tests.support import RepositoryTestCase


class TranscriptTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.students = StudentService(self.repository)
        self.courses = CourseService(self.repository)
        self.grades = GradeService(self.repository)
        self.students.add_student(self.make_student())
        self.courses.add_course(self.make_course("GL301", title="Software Architecture"))
        self.courses.add_course(self.make_course("GL302", title="Databases", credits=5))

    def test_report_contains_course_titles(self):
        self.grades.add_grade("S001", "GL301", 15)
        report = self.grades.get_report("S001")
        self.assertEqual(report["rows"][0]["course_title"], "Software Architecture")

    def test_general_average_is_the_mean_of_course_averages(self):
        self.grades.add_grade("S001", "GL301", 12)
        self.grades.add_grade("S001", "GL302", 16)
        report = self.grades.get_report("S001")
        self.assertEqual(report["average"], 14.0)

    def test_student_below_ten_is_not_admitted(self):
        self.grades.add_grade("S001", "GL301", 8)
        report = self.grades.get_report("S001")
        self.assertFalse(report["admitted"])

    def test_student_at_ten_is_admitted(self):
        self.grades.add_grade("S001", "GL301", 10)
        report = self.grades.get_report("S001")
        self.assertTrue(report["admitted"])

    def test_report_without_grade_has_zero_average(self):
        report = self.grades.get_report("S001")
        self.assertEqual(report["rows"], [])
        self.assertEqual(report["average"], 0.0)

    def test_report_for_unknown_student_raises(self):
        with self.assertRaises(NotFoundError):
            self.grades.get_report("S999")


if __name__ == "__main__":
    unittest.main()
