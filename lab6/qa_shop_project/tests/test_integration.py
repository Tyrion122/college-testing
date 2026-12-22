import pytest
from shop.shopping_cart import ShoppingCart
from shop.order_service import OrderService


def test_it01_create_and_confirm_order():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000, 2)
    order = OrderService()

    order.create_order(cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000

    order.confirm()
    assert order.status() == "CONFIRMED"


def test_it02_discount_and_delivery():
    cart = ShoppingCart()
    cart.add_item("Monitor", 110_000, 1)
    cart.apply_discount(20)
    order = OrderService()

    assert cart.total() == 88_000
    order.create_order(cart, "Lviv, 2")
    assert order.total() == 96_000


def test_it03_empty_cart_does_not_create_order():
    cart = ShoppingCart()
    order = OrderService()

    with pytest.raises(ValueError):
        order.create_order(cart, "Lviv, 1")
    assert order.status() == "NEW"
    assert order.total() == 0


def test_order_total_is_immutable_after_cart_change():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000, 2)
    order = OrderService()
    order.create_order(cart, "Lviv, 1")

    cart.clear()
    cart.add_item("Laptop", 500_000, 1)
    assert order.total() == 68_000