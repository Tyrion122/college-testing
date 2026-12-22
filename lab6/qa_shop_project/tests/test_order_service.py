from unittest.mock import Mock
import pytest
from shop.order_service import OrderService


@pytest.fixture
def order():
    return OrderService()


def make_mock_cart(item_count: int, total: int) -> Mock:
    mock_cart = Mock()
    mock_cart.item_count.return_value = item_count
    mock_cart.total.return_value = total
    return mock_cart


def test_initial_state(order):
    assert order.status() == "NEW"
    assert order.total() == 0


def test_create_order_paid_delivery(order):
    mock_cart = make_mock_cart(item_count=2, total=60_000)
    order.create_order(mock_cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000


@pytest.mark.parametrize("address", ["", "   ", 123, None])
def test_create_order_invalid_address(order, address):
    mock_cart = make_mock_cart(item_count=1, total=50_000)
    with pytest.raises(ValueError):
        order.create_order(mock_cart, address)
    assert order.status() == "NEW"
    assert order.total() == 0


def test_create_order_empty_cart(order):
    mock_cart = make_mock_cart(item_count=0, total=0)
    with pytest.raises(ValueError):
        order.create_order(mock_cart, "Lviv, 1")
    assert order.status() == "NEW"
    assert order.total() == 0


@pytest.mark.parametrize(
    "amount,is_free,delivery",
    [
        (0, False, 8_000),
        (99_999, False, 8_000),
        (100_000, True, 0),
        (100_001, True, 0),
    ],
)
def test_delivery_boundaries(order, amount, is_free, delivery):
    assert order.is_free_delivery(amount) is is_free
    assert order.calculate_delivery(amount) == delivery


@pytest.mark.parametrize("amount", [-1, 100.5, True, "100000"])
def test_delivery_invalid_amount(order, amount):
    with pytest.raises(ValueError):
        order.is_free_delivery(amount)
    with pytest.raises(ValueError):
        order.calculate_delivery(amount)


def test_confirm_and_double_confirm(order):
    order.create_order(make_mock_cart(1, 50_000), "Lviv, 1")
    order.confirm()
    assert order.status() == "CONFIRMED"
    with pytest.raises(ValueError):
        order.confirm()
    assert order.status() == "CONFIRMED"


def test_cancel_from_created_and_double_cancel(order):
    order.create_order(make_mock_cart(1, 50_000), "Lviv, 1")
    order.cancel()
    assert order.status() == "CANCELLED"
    with pytest.raises(ValueError):
        order.cancel()
    assert order.status() == "CANCELLED"


def test_invalid_transitions_from_new(order):
    with pytest.raises(ValueError):
        order.confirm()
    with pytest.raises(ValueError):
        order.cancel()
    assert order.status() == "NEW"


def test_cancel_after_confirm_raises(order):
    order.create_order(make_mock_cart(1, 50_000), "Lviv, 1")
    order.confirm()
    with pytest.raises(ValueError):
        order.cancel()
    assert order.status() == "CONFIRMED"


def test_recreate_order_after_created_raises(order):
    mock_cart = make_mock_cart(1, 50_000)
    order.create_order(mock_cart, "Lviv, 1")
    with pytest.raises(ValueError):
        order.create_order(mock_cart, "Kyiv, 2")
    assert order.status() == "CREATED"