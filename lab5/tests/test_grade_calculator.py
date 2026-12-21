import pytest
from app.grade_calculator import GradeCalculator


@pytest.fixture
def calc():
    return GradeCalculator()


def test_validate_valid(calc):
    assert calc.validate([0, 100]) is None


@pytest.mark.parametrize("grades", [[], [-1], [101], [1.5], None])
def test_validate_invalid(calc, grades):
    with pytest.raises(ValueError):
        calc.validate(grades)


@pytest.mark.parametrize("grades,expected", [([0, 100], 50), ([60, 61], 60.5)])
def test_average(calc, grades, expected):
    assert calc.average(grades) == expected


@pytest.mark.parametrize(
    "grades,expected",
    [
        ([90], "A"),
        ([89], "B"),
        ([82], "B"),
        ([81], "C"),
        ([74], "C"),
        ([73], "D"),
        ([64], "D"),
        ([63], "E"),
        ([60], "E"),
        ([59], "FX"),
        ([35], "FX"),
        ([34], "F"),
    ],
)
def test_ects(calc, grades, expected):
    assert calc.ects(grades) == expected


@pytest.mark.parametrize(
    "grades,expected",
    [([59], False), ([60], True), ([59, 60], False)],
)
def test_is_passed(calc, grades, expected):
    assert calc.is_passed(grades) is expected


def test_empty_list_raises_in_all_methods(calc):
    with pytest.raises(ValueError):
        calc.average([])
    with pytest.raises(ValueError):
        calc.ects([])
    with pytest.raises(ValueError):
        calc.is_passed([])