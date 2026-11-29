class PrintCreationMixin:
    """Миксин: печатает информацию о создании объекта и даёт repr для отладки."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        init_name = self.__class__.__name__
        print(f"{init_name}({repr(name)}, {repr(description)}, {price}, {quantity})")
        super().__init__(name, description, price, quantity)
