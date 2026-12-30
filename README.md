# CampusFlow — University Course Enrollment, Grading & Tuition API

Demo repository for **AI-PSLC** in the **Education** domain.

## Contents
- `app/` — FastAPI application covering enrollment, waitlists, grading, appeals, transcripts, and tuition refunds.
- `tests/` — Pytest suite for current baseline behavior.
- `docs/academic-policies.md` — Official university academic & financial policies (contains rules that diverge from the current code—ideal for AI-PSLC gap analysis).
- `docs/as-is-system-spec.md` — Current architecture, API surface, and data model.
- `docs/new-features-requirements.md` — New feature PRD ready to feed into AI-PSLC's **Requirements → Design → Code → Validate → Release** pipeline.

## Quick start
```bash
pip install -r requirements.txt
pytest -v
uvicorn app.main:app --reload
```
