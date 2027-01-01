"""Tests for the letter grade rule enforced by app.services.grading.post_grade."""
from __future__ import annotations

import pytest

from app.models import GradeRecord
from app.services.grading import VALID_GRADES, GradingError, post_grade

STUDENT_ID = "s1"
COURSE_CODE = "CS101"

# Deliberately a local copy, not VALID_GRADES itself, so any drift fails the suite.
EXPECTED_VALID_GRADES = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "F"]


@pytest.mark.parametrize("letter_grade", ["Z", "PASS"])
def test_REQ_003_post_grade_rejects_letter_grade_outside_valid_grades(letter_grade):
    """The error type and message are pinned to the current implementation.

    If app/services/grading.py changes either, update this test deliberately.
    """
    grades: dict[tuple[str, str], GradeRecord] = {}

    with pytest.raises(GradingError) as exc_info:
        post_grade(grades, STUDENT_ID, COURSE_CODE, letter_grade)

    assert str(exc_info.value) == f"Invalid grade: {letter_grade}"
    assert grades == {}


@pytest.mark.parametrize("letter_grade", EXPECTED_VALID_GRADES)
def test_REQ_004_post_grade_accepts_letter_grade_in_valid_grades(letter_grade):
    assert set(EXPECTED_VALID_GRADES) == set(VALID_GRADES)
    assert len(EXPECTED_VALID_GRADES) == len(VALID_GRADES)
    grades: dict[tuple[str, str], GradeRecord] = {}

    record = post_grade(grades, STUDENT_ID, COURSE_CODE, letter_grade)

    assert isinstance(record, GradeRecord)
    assert record.letter_grade == letter_grade
    assert record.posted_at is not None
    assert grades[(STUDENT_ID, COURSE_CODE)] is record


# This test pins current behaviour: post_grade applies strip().upper() before the
# VALID_GRADES check. Whether case/whitespace variants should be accepted or
# rejected is tracked in the open gap on rule 9df295af-4.
@pytest.mark.parametrize(("letter_grade", "stored_grade"), [("b+", "B+"), (" a ", "A")])
def test_REQ_005_post_grade_variant_letter_grade_behaviour_is_pinned(letter_grade, stored_grade):
    grades: dict[tuple[str, str], GradeRecord] = {}

    record = post_grade(grades, STUDENT_ID, COURSE_CODE, letter_grade)

    assert record.letter_grade == stored_grade
    assert grades == {(STUDENT_ID, COURSE_CODE): record}


def test_qa_round_two_empty_grade():
    grades: dict[tuple[str, str], GradeRecord] = {}

    with pytest.raises(GradingError):
        post_grade(grades, STUDENT_ID, COURSE_CODE, "")

    assert grades == {}


def test_qa_round_three_none_grade():
    grades: dict[tuple[str, str], GradeRecord] = {}

    with pytest.raises(GradingError):
        post_grade(grades, STUDENT_ID, COURSE_CODE, "Z")

    assert grades == {}
