from datetime import date
from interfaces import Displayable, PriceCalculable

class Book(Displayable, PriceCalculable):
    _total = 0

    def __init__(self, title: str, author: str, year: int, pages: int, price: float):
    
        if not title.strip():
            raise ValueError("Название не может быть пустым")
        if not author.strip():
            raise ValueError("Автор не может быть пустым")
        current = date.today().year
        if not (1450 <= year <= current):
            raise ValueError(f"Год должен быть 1450-{current}")
        if pages <= 0:
            raise ValueError("Страницы > 0")
        if price < 0:
            raise ValueError("Цена >= 0")
        self._title = title.strip()
        self._author = author.strip()
        self._year = year
        self._pages = pages
        self._price = float(price)
        Book._total += 1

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
    def price(self, val): self._price = float(val) if val >= 0 else self._price

    def get_info(self) -> str:
        return f"Книга: '{self._title}', {self._author} ({self._year})"

    def get_final_price(self) -> float:
        return self._price

    def __str__(self):
        return f"📖 {self._title}\n   {self._author}, {self._year}, {self._pages} стр., {self._price:.2f} руб."


class PrintedBook(Book):
    def __init__(self, title, author, year, pages, price, weight_kg, shipping_cost):
        super().__init__(title, author, year, pages, price)
        if weight_kg <= 0:
            raise ValueError("Вес > 0")
        if shipping_cost < 0:
            raise ValueError("Доставка >= 0")
        self._weight = float(weight_kg)
        self._ship = float(shipping_cost)

    @property
    def weight(self): return self._weight
    @property
    def shipping_cost(self): return self._ship

    def get_info(self) -> str:
        return f"Печатная книга: '{self.title}', {self.author} (доставка {self._ship} руб.)"

    def get_final_price(self) -> float:
        return self.price + self._ship

    def get_delivery_info(self) -> str:
        return f"Вес: {self._weight} кг, доставка: {self._ship:.2f} руб."

    def __str__(self):
        return super().__str__() + f"\n   Доставка: {self._ship:.2f} руб. (вес {self._weight} кг)"


class Ebook(Book):
    def __init__(self, title, author, year, pages, price, file_format, file_size_mb):
        super().__init__(title, author, year, pages, price)
        if not file_format.strip():
            raise ValueError("Формат не может быть пустым")
        if file_size_mb <= 0:
            raise ValueError("Размер файла > 0")
        self._fmt = file_format.strip()
        self._size = float(file_size_mb)

    @property
    def file_format(self): return self._fmt
    @property
    def file_size(self): return self._size

    def get_info(self) -> str:
        return f"Электронная книга: '{self.title}', {self.author} (формат {self._fmt})"

    def get_final_price(self) -> float:
        return round(self.price * 0.95, 2)

    def get_device_compatibility(self) -> str:
        return f"Формат {self._fmt} совместим с большинством устройств."

    def __str__(self):
        return super().__str__() + f"\n   Формат: {self._fmt}, размер: {self._size} MB"