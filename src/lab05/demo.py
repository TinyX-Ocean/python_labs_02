from models import Book, PrintedBook, Ebook
from collection import Library
import strategies as strat

def main():
    print("Создание коллекции из 5 книг:")
    lib = Library()
    b1 = Book("Война и мир", "Лев Толстой", 1869, 1225, 450.0)
    b2 = PrintedBook("Анна Каренина", "Лев Толстой", 1877, 864, 400.0, 0.85, 150.0)
    b3 = Ebook("Преступление и наказание", "Фёдор Достоевский", 1866, 672, 320.0, "EPUB", 2.5)
    b4 = Book("Идиот", "Фёдор Достоевский", 1869, 640, 350.0)
    b5 = PrintedBook("Мастер и Маргарита", "Михаил Булгаков", 1967, 480, 380.0, 0.6, 120.0)
    for book in [b1, b2, b3, b4, b5]:
        lib.add(book)
    print(lib)

    print("\n--- Сортировка по названию ---")
    lib.sort_by(strat.by_title)
    for book in lib:
        print(f"  {book.title} - {book.author}")

    print("\n--- Сортировка по цене (убывание) ---")
    lib.sort_by(strat.by_price, reverse=True)
    for book in lib:
        print(f"  {book.title}: {book.price:.2f} руб.")

    print("\n--- Сортировка по году, затем по цене ---")
    lib.sort_by(strat.by_year_then_price)
    for book in lib:
        print(f"  {book.title}: год {book.year}, цена {book.price:.2f}")

    print("\n--- Фильтрация: толстые книги (>500 стр.) ---")
    long_books = lib.filter_by(strat.is_long_book)
    for book in long_books:
        print(f"  {book.title} ({book.pages} стр.)")

    print("\n--- Фильтрация: только печатные книги ---")
    printed_books = lib.filter_by(strat.is_printed)
    for book in printed_books:
        print(f"  {book.title} - {book.author}")

    print("\n--- map(): названия и авторы ---")
    result = list(map(lambda b: f"{b.title} ({b.author})", lib.get_all()))
    for s in result:
        print(f"  {s}")

    print("\n--- map(): скидка 10% на финальную цену ---")
    discounted = list(map(lambda b: b.get_final_price() * 0.9, lib.get_all()))
    for b, new in zip(lib.get_all(), discounted):
        print(f"  {b.title}: {b.get_final_price():.2f} -> {new:.2f}")

    print("\n--- Фильтр (фабрика): цена <= 380 ---")
    price_filter = strat.make_price_filter(380)
    cheap = list(filter(price_filter, lib.get_all()))
    for b in cheap:
        print(f"  {b.title}: {b.price:.2f} руб.")

    print("\n--- filter_by с lambda: год > 1870 ---")
    after = lib.filter_by(lambda b: b.year > 1870)
    for b in after:
        print(f"  {b.title} ({b.year})")

    print("\n--- Сравнение lambda и именованной функции (сортировка по названию) ---")
    lib.sort_by(lambda b: b.title)
    titles_lambda = [b.title for b in lib]
    lib.sort_by(strat.by_title)
    titles_named = [b.title for b in lib]
    print(f"  Результат одинаков? {titles_lambda == titles_named}")
    print(f"  Первые три названия (lambda): {titles_lambda[:3]}")

    print("\n=== Демонстрация завершена ===")

if __name__ == "__main__":
    main()