import pytest

from grades import compute_final_grade, remark


# ---------------------------------------------------------------------
# EXAMPLE (keep it – it counts as 1 of your 8 tests)
# Arrange – Act – Assert, like Slide 17.
# ---------------------------------------------------------------------
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90             # Arrange
    result = compute_final_grade(prelim, midterm, finals)   # Act
    assert result == pytest.approx(85.5)             # Assert: 24 + 25.5 + 36


# ---------------------------------------------------------------------
# TODO 1 – NORMAL VALUES
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (70, 75, 80, 75.5),     # 21.0 + 22.5 + 32.0 = 75.5
        (90, 92, 95, 92.6),     # 27.0 + 27.6 + 38.0 = 92.6
        (60, 65, 70, 65.5),     # 18.0 + 19.5 + 28.0 = 65.5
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
# TODO 3 – THE PASSING BOUNDARY (remark) -> Partner B will add this
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# TODO 4 – INVALID SCORES -> Partner B will add this
# ---------------------------------------------------------------------
