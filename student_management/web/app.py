"""Flask application exposing the Student Management System as a web dashboard."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from ..errors import DomainError, DuplicateError, NotFoundError, ValidationError
from ..models import Course, Student
from ..repository import JsonRepository
from ..services.courses import CourseService
from ..services.grades import GradeService
from ..services.students import StudentService

DEFAULT_DATABASE = Path("data/db.json")


def create_app(database: str | Path = DEFAULT_DATABASE) -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["DATABASE"] = str(database)
    app.json.sort_keys = False

    # ------------------------------------------------------------------ helpers
    def repository() -> JsonRepository:
        return JsonRepository(app.config["DATABASE"])

    def student_service() -> StudentService:
        return StudentService(repository())

    def course_service() -> CourseService:
        return CourseService(repository())

    def grade_service() -> GradeService:
        return GradeService(repository())

    def as_int(value, field: str, default: int) -> int:
        if value in (None, ""):
            return default
        try:
            return int(value)
        except (TypeError, ValueError):
            raise ValidationError(f"{field} must be a number.") from None

    def serialize_student(student: Student) -> dict:
        data = student.to_dict()
        data["full_name"] = student.full_name
        data["average"] = student.average
        data["admitted"] = student.is_admitted
        data["marks"] = sum(len(scores) for scores in student.grades.values())
        return data

    # -------------------------------------------------------------------- pages
    @app.get("/")
    def index():
        return render_template("index.html")

    # ---------------------------------------------------------------------- api
    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok", "database": app.config["DATABASE"]})

    @app.get("/api/students")
    def list_students():
        term = request.args.get("q", "").strip()
        service = student_service()
        students = service.search(term) if term else service.list_students()
        return jsonify([serialize_student(student) for student in students])

    @app.post("/api/students")
    def create_student():
        payload = request.get_json(silent=True) or {}
        student = Student(
            student_id=str(payload.get("student_id", "")).strip(),
            first_name=str(payload.get("first_name", "")).strip(),
            last_name=str(payload.get("last_name", "")).strip(),
            email=str(payload.get("email", "")).strip(),
            program=str(payload.get("program", "Software Engineering")).strip(),
            academic_year=as_int(payload.get("academic_year"), "Academic year", 4),
        )
        student_service().add_student(student)
        return jsonify(serialize_student(student)), 201

    @app.get("/api/students/<student_id>")
    def get_student(student_id: str):
        return jsonify(serialize_student(student_service().get_student(student_id)))

    @app.patch("/api/students/<student_id>")
    def update_student(student_id: str):
        payload = request.get_json(silent=True) or {}
        changes = {}
        if "email" in payload:
            changes["email"] = str(payload["email"]).strip()
        if "program" in payload:
            changes["program"] = str(payload["program"]).strip()
        if "academic_year" in payload:
            changes["academic_year"] = as_int(payload["academic_year"], "Academic year", 4)
        student = student_service().update_student(student_id, **changes)
        return jsonify(serialize_student(student))

    @app.get("/api/students/<student_id>/report")
    def student_report(student_id: str):
        report = grade_service().get_report(student_id)
        student = report["student"]
        return jsonify(
            {
                "student": serialize_student(student),
                "grades": student.grades,
                "rows": report["rows"],
                "average": report["average"],
                "admitted": report["admitted"],
            }
        )

    @app.get("/api/courses")
    def list_courses():
        students = student_service().list_students()
        serialized = []
        for course in course_service().list_courses():
            marks = [
                score
                for student in students
                for score in student.grades.get(course.code, [])
            ]
            average = round(sum(marks) / len(marks), 2) if marks else None
            serialized.append(
                {
                    **course.to_dict(),
                    "marks": len(marks),
                    "average": average,
                    "students": sum(1 for s in students if s.grades.get(course.code)),
                }
            )
        return jsonify(serialized)

    @app.post("/api/courses")
    def create_course():
        payload = request.get_json(silent=True) or {}
        course = Course(
            code=str(payload.get("code", "")).strip(),
            title=str(payload.get("title", "")).strip(),
            credits=as_int(payload.get("credits"), "Credits", 4),
            teacher=str(payload.get("teacher", "")).strip(),
        )
        course_service().add_course(course)
        return jsonify(course.to_dict()), 201

    @app.post("/api/grades")
    def create_grade():
        payload = request.get_json(silent=True) or {}
        student = grade_service().add_grade(
            str(payload.get("student_id", "")).strip(),
            str(payload.get("course_code", "")).strip(),
            payload.get("score"),
        )
        return jsonify(serialize_student(student)), 201

    @app.get("/api/stats")
    def stats():
        students = student_service().list_students()
        courses = course_service().list_courses()
        graded = [student for student in students if student.course_averages]
        average = round(sum(s.average for s in graded) / len(graded), 2) if graded else 0.0
        admitted = sum(1 for student in graded if student.is_admitted)
        marks = sum(len(scores) for student in students for scores in student.grades.values())

        course_rows = []
        for course in courses:
            scores = [
                score
                for student in students
                for score in student.grades.get(course.code, [])
            ]
            course_rows.append(
                {
                    "code": course.code,
                    "title": course.title,
                    "average": round(sum(scores) / len(scores), 2) if scores else 0,
                    "marks": len(scores),
                }
            )

        top = sorted(graded, key=lambda s: s.average, reverse=True)[:5]
        programs = Counter(student.program for student in students)
        return jsonify(
            {
                "students": len(students),
                "courses": len(courses),
                "marks": marks,
                "average": average,
                "admitted": admitted,
                "programs": [{"name": name, "count": count} for name, count in programs.most_common()],
                "course_performance": course_rows,
                "top_students": [
                    {
                        "student_id": student.student_id,
                        "full_name": student.full_name,
                        "average": student.average,
                        "program": student.program,
                    }
                    for student in top
                ],
                "recent_students": [
                    serialize_student(student)
                    for student in sorted(students, key=lambda s: s.student_id, reverse=True)[:5]
                ],
            }
        )

    # ------------------------------------------------------------------- errors
    @app.errorhandler(DomainError)
    def handle_domain_error(error: DomainError):
        status = 400
        if isinstance(error, NotFoundError):
            status = 404
        elif isinstance(error, DuplicateError):
            status = 409
        return jsonify({"error": str(error)}), status

    @app.errorhandler(404)
    def handle_not_found(error):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Resource not found."}), 404
        return render_template("index.html"), 404

    return app
