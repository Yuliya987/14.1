from src.product import Product


def test_creation_prints_info(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)
    out = capsys.readouterr().out
    assert "Создан объект класса Product" in out
    assert "Продукт1" in out
    assert "Описание продукта" in out
    assert "1200" in out
