import pytest
from shop.product import Product


def test_product_created_with_valid_data():
    product = Product("Keyboard", 1000, "Peripherals")
    assert product.name == "Keyboard"
    assert product.price == 1000
    assert product.category == "Peripherals"
    assert product.discount_percent == 0


def test_product_empty_name_raises_error():
    with pytest.raises(ValueError):
        Product("", 1000)


def test_product_whitespace_name_raises_error():
    with pytest.raises(ValueError):
        Product("   ", 1000)


def test_product_zero_price_raises_error():
    with pytest.raises(ValueError):
        Product("Keyboard", 0)


def test_product_negative_price_raises_error():
    with pytest.raises(ValueError):
        Product("Keyboard", -100)


def test_product_empty_category_raises_error():
    with pytest.raises(ValueError):
        Product("Keyboard", 1000, "   ")


def test_set_discount_10_percent():
    product = Product("Keyboard", 1000)
    product.set_discount(10)
    assert product.discount_percent == 10
    assert product.get_final_price() == 900.0


def test_get_final_price_with_discount():
    product = Product("Monitor", 10000, discount_percent=25)
    assert product.get_final_price() == 7500.0


def test_zero_discount_keeps_price():
    product = Product("Mouse", 500)
    product.set_discount(0)
    assert product.get_final_price() == 500.0


def test_discount_over_50_raises_error():
    product = Product("Mouse", 500)
    with pytest.raises(ValueError):
        product.set_discount(51)


def test_negative_discount_raises_error():
    product = Product("Mouse", 500)
    with pytest.raises(ValueError):
        product.set_discount(-5)


def test_is_in_category_exact():
    product = Product("Laptop", 30000, "Electronics")
    assert product.is_in_category("Electronics") is True
    assert product.is_in_category("Furniture") is False


def test_is_in_category_case_insensitive():
    product = Product("Laptop", 30000, "Electronics")
    assert product.is_in_category("  electronics  ") is True