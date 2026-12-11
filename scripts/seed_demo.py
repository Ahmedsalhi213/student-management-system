"""Fill a database with the demo data used during the sprint review."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from student_management.errors import DomainError  # noqa: E402
from student_management.models import Course, Student  # noqa: E402
from student_management.repository import JsonRepository  # noqa: E402
from student_management.services.courses import CourseService  # noqa: E402
from student_management.services.grades import GradeService  # noqa: E402
from student_management.services.students import StudentService  # noqa: E402

DATABASE = "data/db.json"

COURSES = [
    Course("GL301", "Software Architecture", 4, "Ouaar Hanane"),
    Course("GL302", "Databases", 5, "Brahim Khaldi"),
    Course("GL303", "Agile Methods", 3, "Ouaar Hanane"),
]

STUDENTS = [
    Student("S001", "Ahmed", "Salhi", "ahmed.salhi@univ-biskra.dz"),
    Student("S002", "Nadia", "Benali", "nadia.benali@univ-biskra.dz"),
    Student("S003", "Yacine", "Meziane", "yacine.meziane@univ-biskra.dz", "Data Science"),
]

GRADES = [
    ("S001", "GL301", 15.5),
    ("S001", "GL302", 12.0),
    ("S002", "GL301", 17.0),
    ("S002", "GL303", 14.5),
    ("S003", "GL302", 9.0),
]


def main() -> None:
    repository = JsonRepository(DATABASE)
    students = StudentService(repository)
    courses = CourseService(repository)
    grades = GradeService(repository)

    for course in COURSES:
        try:
            courses.add_course(course)
        except DomainError as error:
            print(f"course {course.code}: {error}")
    for student in STUDENTS:
        try:
            students.add_student(student)
        except DomainError as error:
            print(f"student {student.student_id}: {error}")
    for student_id, course_code, score in GRADES:
        try:
            grades.add_grade(student_id, course_code, score)
        except DomainError as error:
            print(f"grade {student_id}/{course_code}: {error}")

    print(f"Demo database ready in {DATABASE} ({len(STUDENTS)} students, {len(COURSES)} courses).")


if __name__ == "__main__":
    main()
