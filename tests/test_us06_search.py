"""US06 - search students."""

from __future__ import annotations

import unittest

from student_management.services.students import StudentService
from tests.support import RepositoryTestCase


class SearchStudentTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.students = StudentService(self.repository)
        self.students.add_student(self.make_student("S001", first_name="Ahmed", last_name="Salhi"))
        self.students.add_student(
            self.make_student(
                "S002", first_name="Nadia", last_name="Benali", email="s002@univ-biskra.dz"
            )
        )
        self.students.add_student(
            self.make_student(
                "S003",
                first_name="Yacine",
                last_name="Meziane",
                email="s003@univ-biskra.dz",
                program="Data Science",
            )
        )

    def test_search_by_name_is_case_insensitive(self):
        results = self.students.search("nadia")
        self.assertEqual([s.student_id for s in results], ["S002"])

    def test_search_by_id(self):
        results = self.students.search("S003")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].full_name, "Yacine Meziane")

    def test_search_by_program_returns_all_matching_students(self):
        results = self.students.search("software engineering")
        self.assertEqual([s.student_id for s in results], ["S001", "S002"])

    def test_search_by_partial_email(self):
        results = self.students.search("s003@")
        self.assertEqual([s.student_id for s in results], ["S003"])

    def test_empty_search_returns_nothing(self):
        self.assertEqual(self.students.search("   "), [])

    def test_unknown_term_returns_empty_list(self):
        self.assertEqual(self.students.search("zzzz"), [])


if __name__ == "__main__":
    unittest.main()
