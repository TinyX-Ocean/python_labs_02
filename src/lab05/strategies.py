from typing import Callable
from models import Book, PrintedBook, Ebook

def by_title(item: Book) -> str:
    return item.title

def by_price(item: Book) -> float:
    return item.price

def by_year_then_price(item: Book) -> tuple:
    return (item.year, item.price)

def is_long_book(item: Book) -> bool:
    return item.pages > 500

def is_printed(item: Book) -> bool:
    return isinstance(item, PrintedBook)

def make_price_filter(max_price: float) -> Callable[[Book], bool]:
    def filter_fn(item: Book) -> bool:
        return item.price <= max_price
    return filter_fn