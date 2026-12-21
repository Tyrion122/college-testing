import pytest
from app.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_empty_cart_total(cart):
    assert cart.total() == 0


def test_add_multiple_products(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20, 1)
    assert cart.total() == 40


def test_add_existing_product_increases_quantity(cart):
    cart.add("A", 10, 2)
    cart.add("A", 10, 1)
    assert cart.total() == 30


def test_add_existing_product_different_price_raises(cart):
    cart.add("A", 10, 2)
    with pytest.raises(ValueError):
        cart.add("A", 15, 1)
    assert cart.total() == 20


@pytest.mark.parametrize(
    "name,price,quantity",
    [("", 10, 1), ("A", 0, 1), ("A", 10, 0), ("A", 10, 1.5)],
)
def test_add_invalid_arguments(cart, name, price, quantity):
    with pytest.raises(ValueError):
        cart.add(name, price, quantity)


def test_update_quantity(cart):
    cart.add("A", 10, 2)
    cart.update_quantity("A", 1)
    assert cart.total() == 10


def test_update_quantity_invalid(cart):
    cart.add("A", 10, 2)
    with pytest.raises(ValueError):
        cart.update_quantity("A", 0)
    with pytest.raises(KeyError):
        cart.update_quantity("B", 1)


def test_remove(cart):
    cart.add("A", 10, 2)
    cart.remove("A")
    assert cart.total() == 0
    with pytest.raises(KeyError):
        cart.remove("B")


def test_clear(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20, 1)
    cart.clear()
    assert cart.total() == 0