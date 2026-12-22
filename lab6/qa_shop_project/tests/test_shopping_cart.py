import pytest
from shop.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_add_item(cart):
    cart.add_item("Mouse", 30_000, 2)
    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


def test_add_multiple_and_same_item(cart):
    cart.add_item("Mouse", 30_000)
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Keyboard", 50_000, 1)
    assert cart.item_count() == 4
    assert cart.subtotal() == 140_000


def test_add_same_item_different_price_raises(cart):
    cart.add_item("Mouse", 30_000, 1)
    with pytest.raises(ValueError):
        cart.add_item("Mouse", 35_000, 1)
    assert cart.subtotal() == 30_000


@pytest.mark.parametrize("name", ["", "   ", 123, None])
def test_invalid_name(cart, name):
    with pytest.raises(ValueError):
        cart.add_item(name, 10_000, 1)
    assert cart.item_count() == 0


@pytest.mark.parametrize("price", [0, -1, 2.5, True])
def test_invalid_price(cart, price):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", price)
    assert cart.item_count() == 0


@pytest.mark.parametrize("quantity", [0, -2, 1.5, False])
def test_invalid_quantity(cart, quantity):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", 10_000, quantity)
    assert cart.item_count() == 0


def test_update_quantity_and_remove(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.update_quantity("Mouse", 5)
    assert cart.item_count() == 5
    assert cart.subtotal() == 150_000

    cart.remove_item("Mouse")
    assert cart.item_count() == 0
    assert cart.subtotal() == 0


def test_remove_missing_item(cart):
    with pytest.raises(ValueError):
        cart.remove_item("Mouse")


def test_update_quantity_invalid(cart):
    cart.add_item("Mouse", 30_000, 1)
    with pytest.raises(ValueError):
        cart.update_quantity("Keyboard", 2)
    with pytest.raises(ValueError):
        cart.update_quantity("Mouse", 0)
    assert cart.item_count() == 1


@pytest.mark.parametrize(
    "subtotal,percent,expected_total",
    [
        (100_000, 0, 100_000),
        (100_000, 10, 90_000),
        (110_000, 20, 88_000),
        (100_000, 30, 70_000),
        (999, 10, 900),
    ],
)
def test_apply_discount_and_total(cart, subtotal, percent, expected_total):
    cart.add_item("Item", subtotal, 1)
    cart.apply_discount(percent)
    assert cart.total() == expected_total


@pytest.mark.parametrize("percent", [-1, 31, 10.5, True, "10"])
def test_invalid_discount_keeps_previous_state(cart, percent):
    cart.add_item("Mouse", 30_000, 1)
    cart.apply_discount(10)
    with pytest.raises(ValueError):
        cart.apply_discount(percent)
    assert cart.total() == 27_000


def test_clear_resets_items_and_discount(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.apply_discount(10)
    cart.clear()
    assert cart.item_count() == 0
    assert cart.subtotal() == 0
    assert cart.total() == 0
    cart.clear()
    assert cart.item_count() == 0