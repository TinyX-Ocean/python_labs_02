from base import Book

class PrintedBook(Book):
    def __init__(self, title: str, author: str, year: int, pages: int, price: float,
                 weight_kg: float, shipping_cost: float):
        super().__init__(title, author, year, pages, price)
        self.__weight = self._validate_weight(weight_kg)
        self.__shipping_cost = self._validate_shipping_cost(shipping_cost)

    @staticmethod
    def _validate_weight(weight: float) -> float:
        if not isinstance(weight, (int, float)):
            raise TypeError("Вес должен быть числом")
        if weight <= 0:
            raise ValueError("Вес должен быть положительным")
        return float(weight)

    @staticmethod
    def _validate_shipping_cost(cost: float) -> float:
        if not isinstance(cost, (int, float)):
            raise TypeError("Стоимость доставки должна быть числом")
        if cost < 0:
            raise ValueError("Стоимость доставки не может быть отрицательной")
        return float(cost)

    @property
    def weight(self) -> float:
        return self.__weight
    @property
    def shipping_cost(self) -> float:
        return self.__shipping_cost

    def get_delivery_info(self) -> str:
        return f"Вес: {self.__weight} кг, доставка: {self.__shipping_cost:.2f} руб."

    def calculate_final_price(self) -> float:
        return self.price + self.__shipping_cost

    def __str__(self) -> str:
        return super().__str__() + f"\n   Доставка: {self.__shipping_cost:.2f} руб. (вес {self.__weight} кг)"


class Ebook(Book):
    def __init__(self, title: str, author: str, year: int, pages: int, price: float,
                 file_format: str, file_size_mb: float):
        super().__init__(title, author, year, pages, price)
        self.__format = self._validate_format(file_format)
        self.__file_size = self._validate_file_size(file_size_mb)

    @staticmethod
    def _validate_format(fmt: str) -> str:
        if not isinstance(fmt, str):
            raise TypeError("Формат должен быть строкой")
        fmt = fmt.strip()
        if len(fmt) == 0:
            raise ValueError("Формат не может быть пустым")
        return fmt

    @staticmethod
    def _validate_file_size(size: float) -> float:
        if not isinstance(size, (int, float)):
            raise TypeError("Размер файла должен быть числом")
        if size <= 0:
            raise ValueError("Размер файла должен быть положительным")
        return float(size)

    @property
    def file_format(self) -> str:
        return self.__format
    @property
    def file_size(self) -> float:
        return self.__file_size

    def get_device_compatibility(self) -> str:
        return f"Формат {self.__format} совместим с большинством устройств."

    def calculate_final_price(self) -> float:
        return round(self.price * 0.95, 2)

    def __str__(self) -> str:
        return super().__str__() + f"\n   Формат: {self.__format}, размер: {self.__file_size} MB"