from src.product import Product


def test_creation_prints_info(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)
    out = capsys.readouterr().out
    expected = "Product('Продукт1', 'Описание продукта', 1200, 10)\n"
    assert out == expected


def test_repr(product1):
    """Проверка repr для отладки"""
    assert repr(product1) == (
        "Product('Samsung Galaxy S23 Ultra', '256GB, Серый цвет', 180000.0, 5)"
    )
