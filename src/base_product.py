from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Базовый абстрактный класс товаров."""
    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int
    ) -> None:
        self.name = name
        self.description = description
        self._price = price if self._validate_price(price) else price
        self.quantity = quantity

    @staticmethod
    def _validate_price(price: float) -> bool:
        return price > 0

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif value < getattr(self, "_price", value):
            answer = input("Понизить цену? (да/нет): ")
            if answer.lower() == "y":
                self._price = value
        else:
            self._price = value

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление товара."""

    @abstractmethod
    def __add__(self, other) -> float:
        """Суммирование товаров по полной стоимости (цена * количество)."""
