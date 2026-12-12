"""Web dashboard - HTTP layer over the existing services."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from student_management.web.app import create_app


class WebDashboardTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        database = Path(self._tmp.name) / "db.json"
        self.app = create_app(database)
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def create_student(self, **overrides):
        payload = {
            "student_id": "S001",
            "first_name": "Ahmed",
            "last_name": "Salhi",
            "email": "ahmed.salhi@univ-biskra.dz",
            "program": "Software Engineering",
            "academic_year": 4,
        }
        payload.update(overrides)
        return self.client.post("/api/students", json=payload)

    def test_page_and_static_assets_are_served(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn(b"Student Management System", page.data)
        css = self.client.get("/static/css/styles.css")
        self.assertEqual(css.status_code, 200)
        css.close()

    def test_health_endpoint_reports_the_database(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_create_student_then_list_it(self):
        created = self.create_student()
        self.assertEqual(created.status_code, 201)
        self.assertEqual(created.get_json()["full_name"], "Ahmed Salhi")

        listing = self.client.get("/api/students").get_json()
        self.assertEqual(len(listing), 1)
        self.assertEqual(listing[0]["student_id"], "S001")

    def test_invalid_student_returns_a_business_error(self):
        response = self.create_student(student_id="2026-01")
        self.assertEqual(response.status_code, 400)
        self.assertIn("S001", response.get_json()["error"])

    def test_grade_and_report_endpoints_agree_on_the_average(self):
        self.create_student()
        course = self.client.post(
            "/api/courses",
            json={"code": "GL301", "title": "Software Architecture", "credits": 4, "teacher": "Ouaar Hanane"},
        )
        self.assertEqual(course.status_code, 201)
        grade = self.client.post(
            "/api/grades",
            json={"student_id": "S001", "course_code": "GL301", "score": 15.5},
        )
        self.assertEqual(grade.status_code, 201)

        report = self.client.get("/api/students/S001/report").get_json()
        self.assertEqual(report["average"], 15.5)
        self.assertTrue(report["admitted"])
        self.assertEqual(report["rows"][0]["course_title"], "Software Architecture")

    def test_unknown_student_returns_404(self):
        response = self.client.get("/api/students/S999/report")
        self.assertEqual(response.status_code, 404)
        self.assertIn("S999", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
