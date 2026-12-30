# CampusFlow — New Features Product Requirements (PRD)

**Status:** Draft for AI-PSLC Demo  
**Domain:** Higher Education (Course Registration, Advising & Financial Aid)

---

## Feature 1: Prerequisite Enforcement & Waiver Workflow *(Must-Have)*
As a **Department Advisor**, I want the system to block enrollment when prerequisites are missing while allowing an approved waiver exception, so that students are placed into courses they are prepared to succeed in.

### Acceptance Criteria
- **AC-1.1:** Given a student has not completed `CS101`, when they call `POST /enrollments` for `CS201` without a waiver, then the API returns `400` listing `["CS101"]` as missing prerequisites.
- **AC-1.2:** Given an advisor creates an approved waiver for `(student_id, course_code, reason, approved_by)`, when the student enrolls in `CS201`, then enrollment succeeds and records the waiver ID.
- **AC-1.3:** Given a student has an active financial hold, when they attempt to enroll even with a waiver, then enrollment is still blocked.

---

## Feature 2: Automated Waitlist Promotion & Seat-Hold Expiry *(Must-Have)*
As a **Registrar**, I want dropped seats to automatically promote the next eligible waitlisted student (respecting prerequisites) with a 24-hour notification event, so that courses stay full without manual intervention.

### Acceptance Criteria
- **AC-2.1:** Given `CS101` is at capacity and `stu-102` is first on the waitlist, when `stu-101` drops `CS101`, then `stu-102` is automatically moved to `enrolled` and removed from `waitlist`.
- **AC-2.2:** Given the first waitlisted student has a financial hold or missing prerequisite, when a seat opens, then the system skips them and promotes the next eligible student.
- **AC-2.3:** When a student is promoted, then the response includes `promoted_student_id` and emits a `waitlist.promoted` notification payload.

---

## Feature 3: Policy-Compliant Grade Appeals & Secure Overrides *(Must-Have)*
As an **Academic Dean**, I want grade appeals restricted to 14 days after posting and grade overrides restricted to authorized roles with audit records, so that academic records remain defensible during accreditation audits.

### Acceptance Criteria
- **AC-3.1:** Given a grade was posted 15 days ago, when a student calls `POST /grades/appeals`, then the request is rejected with `400` explaining the 14-day window has closed.
- **AC-3.2:** Given a grade was posted 3 days ago, when a student submits an appeal with a reason, then the appeal is accepted and recorded.
- **AC-3.3:** Given a caller without role `registrar` or `instructor` calls `POST /grades/override`, then the API returns `403`.
- **AC-3.4:** Transcript search must use parameterized queries rather than string concatenation.

---

## Feature 4: Tiered Tuition Refund Calculator & Credit Ledger *(Should-Have)*
As a **Bursar**, I want course drop refunds calculated strictly by policy tiers (100% / 50% / 0%) and returned with a clear breakdown, so that university revenue and student billing match published policy.

### Acceptance Criteria
- **AC-4.1:** Given a student drops within 7 days of enrollment, then `refund_rate` is `1.0` and `refund_usd` equals `amount_paid_usd`.
- **AC-4.2:** Given a student drops between days 8 and 14, then `refund_rate` is `0.5`.
- **AC-4.3:** Given a student drops on day 15 or later, then `refund_rate` is `0.0` and `refund_usd` is `0.0`.
