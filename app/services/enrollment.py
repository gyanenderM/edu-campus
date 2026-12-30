"""Enrollment and waitlist business logic.

INTENTIONAL DEMO GAPS (vs docs/academic-policies.md):
1. Policy POL-ENR-01 requires passing all prerequisite courses before enrollment.
   Current implementation does NOT check course.prerequisites.
2. Policy POL-ENR-02 requires auto-promoting the first waitlisted student when a seat opens.
   Current drop_course() only removes the student without promoting from course.waitlist.
"""
from __future__ import annotations

from ..models import Course, EnrollmentRecord, Student


class EnrollmentError(ValueError):
    pass


def enroll_student(
    student: Student,
    course: Course,
    enrollments: dict[tuple[str, str], EnrollmentRecord],
) -> dict:
    if student.financial_hold:
        raise EnrollmentError(f"Student {student.id} has an active financial hold")
    if student.id in course.enrolled:
        raise EnrollmentError(f"Student {student.id} is already enrolled in {course.code}")

    # GAP POL-ENR-01: prerequisite check intentionally omitted.
    if len(course.enrolled) < course.capacity:
        course.enrolled.append(student.id)
        rec = EnrollmentRecord(student_id=student.id, course_code=course.code, amount_paid_usd=course.tuition_usd)
        enrollments[(student.id, course.code)] = rec
        return {"status": "enrolled", "student_id": student.id, "course_code": course.code}

    if student.id not in course.waitlist:
        course.waitlist.append(student.id)
    position = course.waitlist.index(student.id) + 1
    return {"status": "waitlisted", "student_id": student.id, "course_code": course.code, "position": position}


def drop_course(
    student_id: str,
    course: Course,
    enrollments: dict[tuple[str, str], EnrollmentRecord],
) -> dict:
    if student_id not in course.enrolled:
        raise EnrollmentError(f"Student {student_id} is not enrolled in {course.code}")
    course.enrolled.remove(student_id)
    enrollments.pop((student_id, course.code), None)

    # GAP POL-ENR-02: waitlist auto-promotion intentionally omitted.
    return {"status": "dropped", "student_id": student_id, "course_code": course.code, "seats_open": course.capacity - len(course.enrolled)}
