from models import Book, PrintedBook, Ebook
from container import TypedCollection

def main() -> None:
    print("=== Демонстрация TypedCollection (Generic) ===")

    print("\n--- 1. Создание коллекции книг ---")
    books: TypedCollection[Book] = TypedCollection()

    b1 = Book("Война и мир", "Лев Толстой", 1869, 1225, 450.0)
    b2 = PrintedBook("Анна Каренина", "Лев Толстой", 1877, 864, 400.0, 0.85, 150.0)
    b3 = Ebook("Преступление и наказание", "Фёдор Достоевский", 1866, 672, 320.0, "EPUB", 2.5)
    b4 = Book("Идиот", "Фёдор Достоевский", 1869, 640, 350.0)

    books.add(b1)
    books.add(b2)
    books.add(b3)
    books.add(b4)

    print(f"Добавлено {len(books)} книг:")
    print(books)

    print("\n--- 2. Поиск find() ---")
    found = books.find(lambda b: b.title == "Идиот")
    print(f"Книга 'Идиот' найдена: {found.title if found else 'нет'}")

    not_found = books.find(lambda b: b.pages > 2000)
    print(f"Книга с >2000 страниц: {not_found is None} (None)")

    print("\n--- 3. Фильтрация filter() ---")
    tolstoy_books = books.filter(lambda b: b.author == "Лев Толстой")
    print(f"Книги Льва Толстого ({len(tolstoy_books)}):")
    for book in tolstoy_books:
        print(f"  {book.title}")

    print("\n--- 4. map() — преобразование в список названий (list[str]) ---")
    titles: list[str] = books.map(lambda b: b.title)
    print("Названия:", titles)

    print("\n--- map() — преобразование в список финальных цен (list[float]) ---")
    final_prices: list[float] = books.map(lambda b: b.get_final_price())
    print("Финальные цены:", [f"{p:.2f}" for p in final_prices])

    print("\n--- 5. TypedCollection с другим типом (int) ---")
    numbers: TypedCollection[int] = TypedCollection()
    numbers.add(10)
    numbers.add(20)
    numbers.add(30)
    doubled: list[int] = numbers.map(lambda x: x * 2)
    print("Числа:", numbers.get_all())
    print("Удвоенные:", doubled)

    print("\n=== Демонстрация завершена ===")

if __name__ == "__main__":
    main()