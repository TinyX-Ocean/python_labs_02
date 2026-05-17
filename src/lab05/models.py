from datetime import date

class Book:
    _total = 0

    def __init__(self, title: str, author: str, year: int, pages: int, price: float):
        self._title = self._validate_title(title)
        self._author = self._validate_author(author)
        self._year = self._validate_year(year)
        self._pages = self._validate_pages(pages)
        self._price = self._validate_price(price)
        Book._total += 1

    @staticmethod
    def _validate_title(title):
        if not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Название не может быть пустым")
        return title.strip()

    @staticmethod
    def _validate_author(author):
        if not isinstance(author, str) or len(author.strip()) == 0:
            raise ValueError("Автор не может быть пустым")
        return author.strip()

    @staticmethod
    def _validate_year(year):
        if not isinstance(year, int):
            raise TypeError("Год должен быть целым числом")
        current = date.today().year
        if year < 1450 or year > current:
            raise ValueError(f"Год должен быть между 1450 и {current}")
        return year

    @staticmethod
    def _validate_pages(pages):
        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("Количество страниц должно быть положительным")
        return pages

    @staticmethod
    def _validate_price(price):
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Цена не может быть отрицательной")
        return float(price)

    @property
    def title(self): return self._title
    @property
    def author(self): return self._author
    @property
    def year(self): return self._year
    @property
    def pages(self): return self._pages
    @property
    def price(self): return self._price

    @price.setter
    def price(self, val): self._price = self._validate_price(val)

    def get_final_price(self) -> float:
        return self._price

    def __str__(self):
        return f"📖 {self._title}\n   {self._author}, {self._year}, {self._pages} стр., {self._price:.2f} руб."


class PrintedBook(Book):
    def __init__(self, title, author, year, pages, price, weight_kg, shipping_cost):
        super().__init__(title, author, year, pages, price)
        self._weight = self._validate_weight(weight_kg)
        self._ship = self._validate_shipping(shipping_cost)

    @staticmethod
    def _validate_weight(weight):
        if not isinstance(weight, (int, float)) or weight <= 0:
            raise ValueError("Вес должен быть положительным")
        return float(weight)

    @staticmethod
    def _validate_shipping(cost):
        if not isinstance(cost, (int, float)) or cost < 0:
            raise ValueError("Стоимость доставки не может быть отрицательной")
        return float(cost)

    @property
    def weight(self): return self._weight
    @property
    def shipping_cost(self): return self._ship

    def get_final_price(self) -> float:
        return self.price + self._ship

    def __str__(self):
        return super().__str__() + f"\n   Доставка: {self._ship:.2f} руб. (вес {self._weight} кг)"


class Ebook(Book):
    def __init__(self, title, author, year, pages, price, file_format, file_size_mb):
        super().__init__(title, author, year, pages, price)
        self._fmt = self._validate_format(file_format)
        self._size = self._validate_size(file_size_mb)

    @staticmethod
    def _validate_format(fmt):
        if not isinstance(fmt, str) or len(fmt.strip()) == 0:
            raise ValueError("Формат не может быть пустым")
        return fmt.strip()

    @staticmethod
    def _validate_size(size):
        if not isinstance(size, (int, float)) or size <= 0:
            raise ValueError("Размер файла должен быть положительным")
        return float(size)

    @property
    def file_format(self): return self._fmt
    @property
    def file_size(self): return self._size

    def get_final_price(self) -> float:
        return round(self.price * 0.95, 2)

    def __str__(self):
        return super().__str__() + f"\n   Формат: {self._fmt}, размер: {self._size} MB"