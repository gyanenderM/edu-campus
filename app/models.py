"""CampusFlow domain models (in-memory store for lightweight demo)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class Student:
    id: str
    name: str
    email: str
    completed_courses: set[str] = field(default_factory=set)
    gpa: float = 0.0
    financial_hold: bool = False


@dataclass
class Course:
    code: str
    title: str
    capacity: int
    tuition_usd: float
    prerequisites: list[str] = field(default_factory=list)
    enrolled: list[str] = field(default_factory=list)
    waitlist: list[str] = field(default_factory=list)


@dataclass
class GradeRecord:
    student_id: str
    course_code: str
    letter_grade: str
    posted_at: datetime = field(default_factory=utcnow)
    appealed: bool = False
    appeal_reason: str | None = None


@dataclass
class EnrollmentRecord:
    student_id: str
    course_code: str
    enrolled_at: datetime = field(default_factory=utcnow)
    amount_paid_usd: float = 0.0
