"""US05 - course management."""

from __future__ import annotations

import unittest

from student_management.errors import DuplicateError, NotFoundError, ValidationError
from student_management.services.courses import CourseService
from tests.support import RepositoryTestCase


class CourseServiceTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.courses = CourseService(self.repository)

    def test_create_course(self):
        self.courses.add_course(self.make_course())
        self.assertEqual(self.courses.get_course("GL301").title, "Software Architecture")

    def test_course_code_format_is_validated(self):
        with self.assertRaises(ValidationError):
            self.courses.add_course(self.make_course(code="software"))

    def test_duplicate_course_is_rejected(self):
        self.courses.add_course(self.make_course())
        with self.assertRaises(DuplicateError):
            self.courses.add_course(self.make_course(title="Other title"))

    def test_credits_must_be_between_1_and_10(self):
        with self.assertRaises(ValidationError):
            self.courses.add_course(self.make_course(credits=0))

    def test_update_course_teacher_and_credits(self):
        self.courses.add_course(self.make_course())
        updated = self.courses.update_course("GL301", teacher="Brahim Khaldi", credits=6)
        self.assertEqual(updated.teacher, "Brahim Khaldi")
        self.assertEqual(updated.credits, 6)

    def test_update_unknown_course_raises(self):
        with self.assertRaises(NotFoundError):
            self.courses.update_course("XX999", title="Nothing")

    def test_list_courses_is_sorted_by_code(self):
        self.courses.add_course(self.make_course("GL302", title="Databases"))
        self.courses.add_course(self.make_course("GL301", title="Architecture"))
        self.assertEqual([c.code for c in self.courses.list_courses()], ["GL301", "GL302"])


if __name__ == "__main__":
    unittest.main()
