from src.base_product import BaseProduct

from src.mixins import PrintCreationMixin


class Product(PrintCreationMixin, BaseProduct):
    """Класс товары"""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int
    ) -> None:
        if quantity <= 0:
            raise ValueError(
                "Товар с нулевым количеством не может быть добавлен"
            )
        super().__init__(name, description, price, quantity)

    def __str__(self):
        """Возвращает строку с товаром"""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    @classmethod
    def new_product(cls, product_data: dict, product_list: list):
        """Метод создает новый товар"""
        name = product_data["name"]
        description = product_data["description"]
        price = product_data["price"]
        quantity = product_data["quantity"]
        for product in product_list:
            if product.name == name:
                product.quantity += quantity
                product.price = max(product.price, price)
                product.description = description
                return product
            else:
                new_product = cls(
                    name=name,
                    description=description,
                    price=price,
                    quantity=quantity
                )
                product_list.append(new_product)
                return new_product

        return product_list

    def __add__(self, other):
        """Складывает общую стоимость товаров одного класса"""
        if type(self) is not type(other):
            raise TypeError("Складывать можно только товары одного класса")
        return (self.price * self.quantity) + (other.price * other.quantity)
