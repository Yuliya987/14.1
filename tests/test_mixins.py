from src.product import Product


def test_creation_prints_info(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)
    out = capsys.readouterr().out
    expected = "Product('Продукт1', 'Описание продукта', 1200, 10)"
    assert out == expected
