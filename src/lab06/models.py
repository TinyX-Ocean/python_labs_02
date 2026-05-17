from datetime import date

class Book:
    _total: int = 0

    def __init__(self, title: str, author: str, year: int, pages: int, price: float) -> None:
        self._title: str = self._validate_title(title)
        self._author: str = self._validate_author(author)
        self._year: int = self._validate_year(year)
        self._pages: int = self._validate_pages(pages)
        self._price: float = self._validate_price(price)
        Book._total += 1

    @staticmethod
    def _validate_title(title: str) -> str:
        if not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Название не может быть пустым")
        return title.strip()

    @staticmethod
    def _validate_author(author: str) -> str:
        if not isinstance(author, str) or len(author.strip()) == 0:
            raise ValueError("Автор не может быть пустым")
        return author.strip()

    @staticmethod
    def _validate_year(year: int) -> int:
        if not isinstance(year, int):
            raise TypeError("Год должен быть целым числом")
        current: int = date.today().year
        if year < 1450 or year > current:
            raise ValueError(f"Год должен быть между 1450 и {current}")
        return year

    @staticmethod
    def _validate_pages(pages: int) -> int:
        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("Количество страниц должно быть положительным")
        return pages

    @staticmethod
    def _validate_price(price: float) -> float:
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Цена не может быть отрицательной")
        return float(price)

    @property
    def title(self) -> str:
        return self._title

    @property
    def author(self) -> str:
        return self._author

    @property
    def year(self) -> int:
        return self._year

    @property
    def pages(self) -> int:
        return self._pages

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, val: float) -> None:
        self._price = self._validate_price(val)

    def get_final_price(self) -> float:
        return self._price

    def __str__(self) -> str:
        return f"📖 {self._title}\n   {self._author}, {self._year}, {self._pages} стр., {self._price:.2f} руб."


class PrintedBook(Book):
    def __init__(self, title: str, author: str, year: int, pages: int, price: float,
                 weight_kg: float, shipping_cost: float) -> None:
        super().__init__(title, author, year, pages, price)
        self._weight: float = self._validate_weight(weight_kg)
        self._ship: float = self._validate_shipping(shipping_cost)

    @staticmethod
    def _validate_weight(weight: float) -> float:
        if not isinstance(weight, (int, float)) or weight <= 0:
            raise ValueError("Вес должен быть положительным")
        return float(weight)

    @staticmethod
    def _validate_shipping(cost: float) -> float:
        if not isinstance(cost, (int, float)) or cost < 0:
            raise ValueError("Стоимость доставки не может быть отрицательной")
        return float(cost)

    @property
    def weight(self) -> float:
        return self._weight

    @property
    def shipping_cost(self) -> float:
        return self._ship

    def get_final_price(self) -> float:
        return self.price + self._ship

    def __str__(self) -> str:
        return super().__str__() + f"\n   Доставка: {self._ship:.2f} руб. (вес {self._weight} кг)"


class Ebook(Book):
    def __init__(self, title: str, author: str, year: int, pages: int, price: float,
                 file_format: str, file_size_mb: float) -> None:
        super().__init__(title, author, year, pages, price)
        self._fmt: str = self._validate_format(file_format)
        self._size: float = self._validate_size(file_size_mb)

    @staticmethod
    def _validate_format(fmt: str) -> str:
        if not isinstance(fmt, str) or len(fmt.strip()) == 0:
            raise ValueError("Формат не может быть пустым")
        return fmt.strip()

    @staticmethod
    def _validate_size(size: float) -> float:
        if not isinstance(size, (int, float)) or size <= 0:
            raise ValueError("Размер файла должен быть положительным")
        return float(size)

    @property
    def file_format(self) -> str:
        return self._fmt

    @property
    def file_size(self) -> float:
        return self._size

    def get_final_price(self) -> float:
        return round(self.price * 0.95, 2)

    def __str__(self) -> str:
        return super().__str__() + f"\n   Формат: {self._fmt}, размер: {self._size} MB"