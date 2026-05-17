from typing import List, Optional, Callable, TypeVar, Generic
from models import Book

class Library:
    def __init__(self) -> None:
        self._items: List[Book] = []

    def add(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError("Можно добавлять только объекты типа Book или его наследников")
        for existing in self._items:
            if (existing.title == book.title and
                existing.author == book.author and
                existing.year == book.year):
                raise ValueError(f"Книга '{book.title}' уже существует")
        self._items.append(book)

    def remove(self, book: Book) -> None:
        if book not in self._items:
            raise ValueError("Такой книги нет в коллекции")
        self._items.remove(book)

    def get_all(self) -> List[Book]:
        return self._items.copy()

    def find_by_title(self, title: str) -> Optional[Book]:
        for book in self._items:
            if book.title.lower() == title.lower():
                return book
        return None

    def find_by_author(self, author: str) -> List[Book]:
        return [b for b in self._items if b.author.lower() == author.lower()]

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __str__(self) -> str:
        if not self._items:
            return "Библиотека пуста."
        lines = [f"Библиотека содержит {len(self)} книг(и):"]
        for i, book in enumerate(self._items, 1):
            lines.append(f"  {i}. {book.title} - {book.author} ({book.year})")
        return "\n".join(lines)


T = TypeVar('T')
R = TypeVar('R')

class TypedCollection(Generic[T]):
    def __init__(self) -> None:
        self._items: List[T] = []

    def add(self, item: T) -> None:
        self._items.append(item)

    def remove(self, item: T) -> None:
        if item not in self._items:
            raise ValueError("Элемент не найден в коллекции")
        self._items.remove(item)

    def get_all(self) -> List[T]:
        return self._items.copy()

    def find(self, predicate: Callable[[T], bool]) -> Optional[T]:
        for item in self._items:
            if predicate(item):
                return item
        return None

    def filter(self, predicate: Callable[[T], bool]) -> List[T]:
        return [item for item in self._items if predicate(item)]

    def map(self, transform: Callable[[T], R]) -> List[R]:
        return [transform(item) for item in self._items]

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __str__(self) -> str:
        if not self._items:
            return "Коллекция пуста."
        return "\n".join(str(item) for item in self._items)