import pytest
from shop.product import Product
from shop.inventory import Inventory


def test_add_new_product():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 5)
    assert inventory.get_quantity(keyboard) == 5


def test_add_existing_product_increases_stock():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 5)
    inventory.add_product(keyboard, 3)
    assert inventory.get_quantity(keyboard) == 8


def test_get_quantity():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    inventory.add_product(mouse, 4)
    assert inventory.get_quantity(mouse) == 4


def test_is_available_true():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    inventory.add_product(mouse, 4)
    assert inventory.is_available(mouse, 4) is True


def test_is_available_false():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    inventory.add_product(mouse, 2)
    assert inventory.is_available(mouse, 3) is False


def test_remove_product_decreases_stock():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    inventory.add_product(mouse, 5)
    inventory.remove_product(mouse, 2)
    assert inventory.get_quantity(mouse) == 3


def test_remove_more_than_stock_raises_error():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    inventory.add_product(mouse, 2)
    with pytest.raises(ValueError):
        inventory.remove_product(mouse, 3)


def test_absent_product_has_zero_quantity():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    assert inventory.get_quantity(mouse) == 0


def test_add_zero_quantity_raises_error():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    with pytest.raises(ValueError):
        inventory.add_product(mouse, 0)


def test_remove_negative_quantity_raises_error():
    inventory = Inventory()
    mouse = Product("Mouse", 500)
    inventory.add_product(mouse, 5)
    with pytest.raises(ValueError):
        inventory.remove_product(mouse, -2)


def test_custom_low_stock_limit():
    inventory = Inventory(low_stock_limit=5)
    assert inventory.low_stock_limit == 5


def test_negative_low_stock_limit_raises_error():
    with pytest.raises(ValueError):
        Inventory(low_stock_limit=-1)


def test_get_low_stock_products():
    inventory = Inventory(low_stock_limit=3)
    keyboard = Product("Keyboard", 1000)
    mouse = Product("Mouse", 500)
    inventory.add_product(keyboard, 2)
    inventory.add_product(mouse, 10)
    assert inventory.get_low_stock_products() == [keyboard]


def test_product_equal_to_limit_in_low_stock():
    inventory = Inventory(low_stock_limit=3)
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 3)
    assert keyboard in inventory.get_low_stock_products()


def test_product_above_limit_not_in_low_stock():
    inventory = Inventory(low_stock_limit=3)
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 4)
    assert keyboard not in inventory.get_low_stock_products()


def test_remove_last_unit_leaves_zero():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 1)
    inventory.remove_product(keyboard, 1)
    assert inventory.get_quantity(keyboard) == 0