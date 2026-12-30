# CampusFlow Official Academic & Financial Policies

These are the approved university policies that the **CampusFlow** software must enforce.

## POL-ENR-01 — Prerequisite Enforcement
A student **must** have completed every prerequisite course listed in `course.prerequisites` before enrolling in a course. Students lacking a prerequisite must be rejected with a clear error listing the missing course codes (unless an approved waiver exists).

## POL-ENR-02 — Automatic Waitlist Promotion
When an enrolled student drops a course and at least one student is on the waitlist, the system **must** automatically enroll the first student on the waitlist (FIFO order), remove them from the waitlist, create their enrollment record, and return the promoted student ID in the response.

## POL-ENR-03 — Financial Hold Blocking
Students with an active financial hold (`financial_hold = true`) must be blocked from enrolling in any new course.

## POL-GRD-01 — Valid Letter Grades
Only standard letter grades (`A`, `A-`, `B+`, `B`, `B-`, `C+`, `C`, `D`, `F`) may be recorded.

## POL-GRD-02 — Grade Appeal Window (14 Days)
Students may submit a grade appeal **only within 14 calendar days** of the grade's `posted_at` timestamp. Appeals submitted after 14 days must be rejected.

## POL-GRD-03 — Authorized Grade Overrides
Only authenticated users with the `registrar` or `instructor` role may override a posted grade via `/grades/override`. All overrides must be logged for academic audit.

## POL-FIN-01 — Tiered Tuition Refund Schedule
When an enrolled student drops a course, the tuition refund must follow these tiers based on days elapsed since enrollment:
- **0–7 days:** 100% refund
- **8–14 days:** 50% refund
- **15+ days:** 0% refund (no refund)
