import pytest
from app.discount_calculator import DiscountCalculator


@pytest.fixture
def calc():
    return DiscountCalculator()


@pytest.mark.parametrize(
    "amount,expected",
    [(0, 0), (999, 0), (1000, 5), (1999, 5), (2000, 10), (4999, 10), (5000, 15)],
)
def test_base_discount(calc, amount, expected):
    assert calc.base_discount(amount) == expected


@pytest.mark.parametrize("amount", [-1, 1.5])
def test_base_discount_invalid(calc, amount):
    with pytest.raises(ValueError):
        calc.base_discount(amount)


@pytest.mark.parametrize("loyal,expected", [(True, 10), (False, 0)])
def test_loyalty_discount(calc, loyal, expected):
    assert calc.loyalty_discount(loyal) == expected


def test_loyalty_discount_invalid(calc):
    with pytest.raises(ValueError):
        calc.loyalty_discount(1)


@pytest.mark.parametrize(
    "amount,loyal,expected",
    [(1000, True, 15), (5000, True, 20), (2000, True, 20)],
)
def test_total_discount(calc, amount, loyal, expected):
    assert calc.total_discount(amount, loyal) == expected


@pytest.mark.parametrize(
    "amount,loyal,expected",
    [(1000, False, 950), (5000, True, 4000), (0, False, 0)],
)
def test_final_price(calc, amount, loyal, expected):
    assert calc.final_price(amount, loyal) == expected


@pytest.mark.parametrize("amount,loyal", [(-1, False), (1000, "yes")])
def test_final_price_invalid(calc, amount, loyal):
    with pytest.raises(ValueError):
        calc.final_price(amount, loyal)