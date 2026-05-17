from datetime import date

class Book:
    _total_books_created = 0

    def __init__(self, title: str, author: str, year: int, pages: int, price: float):
        self.__title = self._validate_title(title)
        self.__author = self._validate_author(author)
        self.__year = self._validate_year(year)
        self.__pages = self._validate_pages(pages)
        self.__price = self._validate_price(price)
        Book._total_books_created += 1

    @staticmethod
    def _validate_title(title: str) -> str:
        if not isinstance(title, str):
            raise TypeError("Название должно быть строкой")
        title = title.strip()
        if len(title) == 0:
            raise ValueError("Название не может быть пустым")
        return title

    @staticmethod
    def _validate_author(author: str) -> str:
        if not isinstance(author, str):
            raise TypeError("Автор должен быть строкой")
        author = author.strip()
        if len(author) == 0:
            raise ValueError("Имя автора не может быть пустым")
        return author

    @staticmethod
    def _validate_year(year: int) -> int:
        if not isinstance(year, int):
            raise TypeError("Год должен быть целым числом")
        current_year = date.today().year
        if year < 1450 or year > current_year:
            raise ValueError(f"Год должен быть между 1450 и {current_year}")
        return year

    @staticmethod
    def _validate_pages(pages: int) -> int:
        if not isinstance(pages, int):
            raise TypeError("Количество страниц должно быть целым числом")
        if pages <= 0:
            raise ValueError("Количество страниц должно быть положительным")
        return pages

    @staticmethod
    def _validate_price(price: float) -> float:
        if not isinstance(price, (int, float)):
            raise TypeError("Цена должна быть числом")
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        return float(price)

    @property
    def title(self) -> str:
        return self.__title
    @property
    def author(self) -> str:
        return self.__author
    @property
    def year(self) -> int:
        return self.__year
    @property
    def pages(self) -> int:
        return self.__pages
    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        self.__price = self._validate_price(new_price)

    def is_long(self, threshold: int = 300) -> bool:
        return self.__pages > threshold

    def apply_discount(self, percent: float) -> None:
        if not isinstance(percent, (int, float)):
            raise TypeError("Процент скидки должен быть числом")
        if percent < 0 or percent > 100:
            raise ValueError("Скидка должна быть в диапазоне 0-100")
        self.__price = round(self.__price * (1 - percent / 100), 2)

    def calculate_final_price(self) -> float:
        """Базовый метод (полиморфный) – просто цена"""
        return self.price

    def __str__(self) -> str:
        return (f"📖 {self.__title}\n"
                f"   Автор: {self.__author}\n"
                f"   Год: {self.__year}, {self.__pages:,} стр.\n"
                f"   Цена: {self.__price:.2f} руб.")

    def __repr__(self) -> str:
        return (f"Book('{self.__title}', '{self.__author}', "
                f"{self.__year}, {self.__pages}, {self.__price:.2f})")

    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        return (self.__title == other.__title and
                self.__author == other.__author and
                self.__year == other.__year)

    @classmethod
    def get_total_books_created(cls) -> int:
        return cls._total_books_created