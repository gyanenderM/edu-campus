"""Baseline unit tests for CampusFlow."""
from __future__ import annotations

from app.models import Course, EnrollmentRecord, Student
from app.services.enrollment import drop_course, enroll_student
from app.services.grading import post_grade, submit_appeal
from app.services.tuition import calculate_refund


def test_enroll_and_waitlist():
    c = Course(code="CS101", title="Intro CS", capacity=1, tuition_usd=1000.0)
    s1 = Student(id="s1", name="Asha", email="a@campus.edu")
    s2 = Student(id="s2", name="Liam", email="l@campus.edu")
    enr: dict[tuple[str, str], EnrollmentRecord] = {}

    assert enroll_student(s1, c, enr)["status"] == "enrolled"
    res2 = enroll_student(s2, c, enr)
    assert res2["status"] == "waitlisted"
    assert res2["position"] == 1

    drop_res = drop_course("s1", c, enr)
    assert drop_res["status"] == "dropped"
    assert drop_res["seats_open"] == 1


def test_post_and_appeal_grade():
    grades = {}
    rec = post_grade(grades, "s1", "CS101", "b+")
    assert rec.letter_grade == "B+"
    appealed = submit_appeal(grades, "s1", "CS101", "Check rubric question 3")
    assert appealed.appealed is True


def test_refund_calculation_returns_amount():
    rec = EnrollmentRecord(student_id="s1", course_code="CS101", amount_paid_usd=1200.0)
    out = calculate_refund(rec)
    assert out["refund_usd"] == 1200.0
