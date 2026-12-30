"""Tuition refund calculation.

INTENTIONAL DEMO GAP (vs docs/academic-policies.md):
- Policy POL-FIN-01 defines tiered refunds:
    * 100% refund within 7 days of enrollment
    * 50% refund between 8 and 14 days of enrollment
    * 0% refund after 14 days
- Current implementation ALWAYS refunds 100%.
"""
from __future__ import annotations

from datetime import datetime

from ..models import EnrollmentRecord, utcnow


def calculate_refund(record: EnrollmentRecord, drop_date: datetime | None = None) -> dict:
    drop_dt = drop_date or utcnow()
    days_enrolled = max(0, (drop_dt - record.enrolled_at).days)

    # GAP POL-FIN-01: tiered refund schedule not implemented; always refunds 100%.
    refund_rate = 1.0
    refund_usd = round(record.amount_paid_usd * refund_rate, 2)
    return {
        "student_id": record.student_id,
        "course_code": record.course_code,
        "days_enrolled": days_enrolled,
        "refund_rate": refund_rate,
        "refund_usd": refund_usd,
    }
