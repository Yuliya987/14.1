class PrintCreationMixin:
    """Миксин: печатает информацию и даёт repr для отладки."""

    __slots__ = ()

    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int
    ):
        init_name = self.__class__.__name__
        print(
            f"{init_name}({repr(name)}, {repr(description)}, "
            f"{price}, {quantity})"
        )
        super().__init__(name, description, price, quantity)

    def __repr__(self):
        return (
            f"{self.__class__.__name__}"
            f"('{self.name}', '{self.description}', "
            f"{self.price}, {self.quantity})"
        )
