from typing import List, Optional, Callable, Any
from models import Book

class Library:
    def __init__(self):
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

    def sort_by(self, key_func: Callable[[Book], Any], reverse: bool = False) -> None:
        self._items.sort(key=key_func, reverse=reverse)

    def filter_by(self, predicate: Callable[[Book], bool]) -> List[Book]:
        return list(filter(predicate, self._items))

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