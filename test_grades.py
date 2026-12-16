import pytest

from grades import compute_final_grade, remark


# ---------------------------------------------------------------------
# EXAMPLE (keep it – it counts as 1 of your 8 tests)
# ---------------------------------------------------------------------
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90
    result = compute_final_grade(prelim, midterm, finals)
    assert result == pytest.approx(999.0)


# ---------------------------------------------------------------------
# TODO 1 – NORMAL VALUES
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (70, 75, 80, 75.5),
        (90, 92, 95, 92.6),
        (60, 65, 70, 65.5),
    ],
)
def test_normal_values(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


# ---------------------------------------------------------------------
# TODO 2 – ZERO AND 100
# ---------------------------------------------------------------------
def test_all_zero_scores():
    assert compute_final_grade(0, 0, 0) == pytest.approx(0.0)


def test_all_perfect_scores():
    assert compute_final_grade(100, 100, 100) == pytest.approx(100.0)


# ---------------------------------------------------------------------
# TODO 3 – THE PASSING BOUNDARY (remark)
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "grade, expected_remark",
    [
        (74.99, "FAILED"),
        (75.0, "PASSED"),
        (75.01, "PASSED"),
        (0.0, "FAILED"),
        (100.0, "PASSED"),
    ],
)
def test_remark_boundaries(grade, expected_remark):
    assert remark(grade) == expected_remark


# ---------------------------------------------------------------------
# TODO 4 – INVALID SCORES
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "prelim, midterm, finals",
    [
        (-1, 80, 80),
        (101, 80, 80),
        (80, -0.01, 80),
        (80, 100.01, 80),
        (80, 80, -5),
        (80, 80, 105),
    ],
)
def test_invalid_scores_raise_value_error(prelim, midterm, finals):
    with pytest.raises(ValueError):
        compute_final_grade(prelim, midterm, finals)