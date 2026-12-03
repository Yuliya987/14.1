import pytest
from src.base_product import BaseProduct
from src.product import Product


def test_base_product_cannot_be_instantiated():
    """BaseProduct нельзя создать напрямую — только наследников."""
    with pytest.raises(TypeError):
        BaseProduct("тест", "описание", 100.0, 5)


def test_product_is_subclass_of_base(product1):
    """Product — наследник BaseProduct."""
    assert issubclass(Product, BaseProduct)
    assert isinstance(product1, BaseProduct)
