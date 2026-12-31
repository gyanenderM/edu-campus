"""REQ-011: post_grade rejects a letter grade that is not in VALID_GRADES."""
from __future__ import annotations

import pytest

from app.models import GradeRecord
from app.services.grading import VALID_GRADES, GradingError, post_grade


@pytest.mark.parametrize("letter_grade", ["E", "Z", " e "])
def test_post_grade_rejects_invalid_letter_grade(letter_grade):
    grades: dict[tuple[str, str], GradeRecord] = {}
    assert letter_grade.strip().upper() not in VALID_GRADES

    with pytest.raises(GradingError, match="Invalid grade"):
        post_grade(grades, "s1", "CS101", letter_grade)

    assert ("s1", "CS101") not in grades
    assert grades == {}


def test_post_grade_accepts_valid_letter_grade():
    grades: dict[tuple[str, str], GradeRecord] = {}

    rec = post_grade(grades, "s1", "CS101", "A-")

    assert rec.letter_grade == "A-"
    assert grades[("s1", "CS101")] is rec
