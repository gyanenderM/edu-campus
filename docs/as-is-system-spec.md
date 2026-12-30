# CampusFlow — As-Is System Specification

## Overview
**CampusFlow** is a university backend service handling course registration, waitlists, grade recording/appeals, transcript search, and tuition refunds.

## Architecture
- **Runtime:** Python 3.12 + FastAPI
- **Storage:** In-memory dataclasses (`Student`, `Course`, `GradeRecord`, `EnrollmentRecord`)
- **Modules:**
  - `app/main.py` — HTTP API routes and seeded demo data
  - `app/services/enrollment.py` — `enroll_student`, `drop_course`
  - `app/services/grading.py` — `post_grade`, `submit_appeal`, `build_transcript_search_sql`
  - `app/services/tuition.py` — `calculate_refund`

## API Endpoints
| Method | Path | Purpose |
| :--- | :--- | :--- |
| `GET` | `/health` | Service health check |
| `GET` | `/courses` | List courses, capacities, prerequisites, waitlist counts |
| `POST` | `/enrollments` | Enroll student (or place on waitlist if full) |
| `POST` | `/enrollments/drop` | Drop student from course and calculate tuition refund |
| `POST` | `/grades` | Post a course letter grade |
| `POST` | `/grades/override` | Override an existing grade *(missing role check)* |
| `POST` | `/grades/appeals` | Submit a grade appeal *(missing 14-day window check)* |
| `GET` | `/transcripts/search` | Search transcripts by student name *(uses concatenated SQL)* |

## Known Operational Notes
- Environment variable `CAMPUSFLOW_JWT_SECRET` has a hardcoded development fallback in `app/main.py`.
- No automated email/notification integration exists yet for waitlist promotions or appeal decisions.
