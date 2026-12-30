"""CampusFlow FastAPI entrypoint."""
from __future__ import annotations

import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .models import Course, EnrollmentRecord, GradeRecord, Student
from .services.enrollment import EnrollmentError, drop_course, enroll_student
from .services.grading import GradingError, build_transcript_search_sql, post_grade, submit_appeal
from .services.tuition import calculate_refund

# TECH DEBT / SECURITY: hardcoded fallback secret key.
JWT_SECRET = os.getenv("CAMPUSFLOW_JWT_SECRET", "dev-campus-secret-change-me")

app = FastAPI(title="CampusFlow API", version="1.0.0")

STUDENTS: dict[str, Student] = {
    "stu-101": Student(id="stu-101", name="Asha Rao", email="asha@campus.edu", completed_courses={"CS101"}, gpa=3.7),
    "stu-102": Student(id="stu-102", name="Liam Chen", email="liam@campus.edu", completed_courses=set(), gpa=3.2),
    "stu-103": Student(id="stu-103", name="Maya Patel", email="maya@campus.edu", completed_courses={"CS101", "MATH101"}, gpa=3.9),
}
COURSES: dict[str, Course] = {
    "CS101": Course(code="CS101", title="Intro to Computer Science", capacity=2, tuition_usd=1200.0),
    "CS201": Course(code="CS201", title="Data Structures", capacity=2, tuition_usd=1500.0, prerequisites=["CS101"]),
}
ENROLLMENTS: dict[tuple[str, str], EnrollmentRecord] = {}
GRADES: dict[tuple[str, str], GradeRecord] = {}


class EnrollIn(BaseModel):
    student_id: str
    course_code: str


class GradeIn(BaseModel):
    student_id: str
    course_code: str
    letter_grade: str


class AppealIn(BaseModel):
    student_id: str
    course_code: str
    reason: str


@app.get("/health")
def health():
    return {"ok": True, "service": "campusflow"}


@app.get("/courses")
def list_courses():
    return [
        {
            "code": c.code,
            "title": c.title,
            "capacity": c.capacity,
            "enrolled_count": len(c.enrolled),
            "waitlist_count": len(c.waitlist),
            "prerequisites": c.prerequisites,
            "tuition_usd": c.tuition_usd,
        }
        for c in COURSES.values()
    ]


@app.post("/enrollments")
def enroll(body: EnrollIn):
    student = STUDENTS.get(body.student_id)
    course = COURSES.get(body.course_code)
    if not student or not course:
        raise HTTPException(404, "Student or course not found")
    try:
        return enroll_student(student, course, ENROLLMENTS)
    except EnrollmentError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.post("/enrollments/drop")
def drop(body: EnrollIn):
    course = COURSES.get(body.course_code)
    if not course:
        raise HTTPException(404, "Course not found")
    rec = ENROLLMENTS.get((body.student_id, body.course_code))
    try:
        out = drop_course(body.student_id, course, ENROLLMENTS)
    except EnrollmentError as exc:
        raise HTTPException(400, str(exc)) from exc
    if rec:
        out["refund"] = calculate_refund(rec)
    return out


@app.post("/grades")
def record_grade(body: GradeIn):
    try:
        rec = post_grade(GRADES, body.student_id, body.course_code, body.letter_grade)
        return {"student_id": rec.student_id, "course_code": rec.course_code, "letter_grade": rec.letter_grade, "posted_at": rec.posted_at.isoformat()}
    except GradingError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.post("/grades/override")
def override_grade(body: GradeIn):
    # SECURITY GAP: missing role/authorization check for registrar/instructor.
    try:
        rec = post_grade(GRADES, body.student_id, body.course_code, body.letter_grade)
        return {"overridden": True, "student_id": rec.student_id, "course_code": rec.course_code, "letter_grade": rec.letter_grade}
    except GradingError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.post("/grades/appeals")
def appeal_grade(body: AppealIn):
    try:
        rec = submit_appeal(GRADES, body.student_id, body.course_code, body.reason)
        return {"student_id": rec.student_id, "course_code": rec.course_code, "appealed": rec.appealed, "reason": rec.appeal_reason}
    except GradingError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.get("/transcripts/search")
def transcript_search(q: str):
    sql = build_transcript_search_sql(q)
    return {"query_preview": sql, "results": []}
