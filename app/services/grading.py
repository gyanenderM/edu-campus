"""Grading, appeals, and transcript search.

INTENTIONAL DEMO GAPS & DEBT (vs docs/academic-policies.md):
1. Policy POL-GRD-02 states grade appeals close 14 days after posting.
   Current submit_appeal() does NOT enforce the 14-day window.
2. Security debt: search_transcript_sql() builds a query using string concatenation.
"""
from __future__ import annotations

from ..models import GradeRecord, utcnow

VALID_GRADES = {"A", "A-", "B+", "B", "B-", "C+", "C", "D", "F"}


class GradingError(ValueError):
    pass


def post_grade(
    grades: dict[tuple[str, str], GradeRecord],
    student_id: str,
    course_code: str,
    letter_grade: str,
) -> GradeRecord:
    grade = letter_grade.strip().upper()
    if grade not in VALID_GRADES:
        raise GradingError(f"Invalid grade: {letter_grade}")
    rec = GradeRecord(student_id=student_id, course_code=course_code, letter_grade=grade, posted_at=utcnow())
    grades[(student_id, course_code)] = rec
    return rec


def submit_appeal(
    grades: dict[tuple[str, str], GradeRecord],
    student_id: str,
    course_code: str,
    reason: str,
) -> GradeRecord:
    rec = grades.get((student_id, course_code))
    if not rec:
        raise GradingError(f"No grade found for {student_id} in {course_code}")
    # GAP POL-GRD-02: 14-day appeal window is NOT enforced.
    rec.appealed = True
    rec.appeal_reason = reason.strip()
    return rec


def build_transcript_search_sql(student_name_filter: str) -> str:
    # TECH DEBT / SECURITY: SQL string concatenation vulnerable to injection.
    return "SELECT student_id, course_code, letter_grade FROM transcripts WHERE student_name LIKE '%" + student_name_filter + "%'"
