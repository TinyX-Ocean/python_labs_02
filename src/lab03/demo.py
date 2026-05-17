from base import Book
from models import PrintedBook, Ebook
from collection import Library

def main():

    print("\n- 1. Создание книг -")
    b1 = Book("Война и мир", "Лев Толстой", 1869, 1225, 450.0)
    pb1 = PrintedBook("Анна Каренина", "Лев Толстой", 1877, 864, 400.0,
                      weight_kg=0.85, shipping_cost=150.0)
    eb1 = Ebook("Преступление и наказание", "Фёдор Достоевский", 1866, 672, 320.0,
                file_format="EPUB", file_size_mb=2.5)

    print("\n- 2. Вывод объектов (__str__) -")
    print(pb1)
    print(eb1)

    print("\n- 3. Новые методы -")
    print(f"  Доставка: {pb1.get_delivery_info()}")
    print(f"  Совместимость: {eb1.get_device_compatibility()}")

    print("\n- 4. Полиморфизм (calculate_final_price) -")
    for book in [b1, pb1, eb1]:
        print(f"  {book.title}: базовая {book.price:.2f} -> финальная {book.calculate_final_price():.2f}")

    print("\n- 5. Добавление всех книг в библиотеку -")
    lib = Library()
    lib.add(b1)
    lib.add(pb1)
    lib.add(eb1)
    print(lib)

    print("\n- 6. Проверка типов (isinstance) -")
    for book in lib.get_all():
        if isinstance(book, PrintedBook):
            print(f"  {book.title} -> Печатная, вес {book.weight} кг")
        elif isinstance(book, Ebook):
            print(f"  {book.title} -> Электронная, формат {book.file_format}")
        else:
            print(f"  {book.title} -> Обычная книга")

    print("\n- 7. Полиморфный вызов для коллекции -")
    for book in lib:
        print(f"  {book.title}: финальная цена = {book.calculate_final_price():.2f}")

    print("\n- 8. Попытка добавить дубликат -")
    try:
        lib.add(b1)
    except ValueError as e:
        print(f"  Ошибка: {e}")

    print("\n- 9. Проверка валидации -")
    try:
        bad = PrintedBook("Фейк", "Автор", 2000, 100, 50, weight_kg=-1, shipping_cost=0)
    except ValueError as e:
        print(f"  Ошибка печатной книги: {e}")
    try:
        bad = Ebook("Фейк", "Автор", 2000, 100, 50, file_format="", file_size_mb=1)
    except ValueError as e:
        print(f"  Ошибка электронной книги: {e}")

    print("\n=== Демонстрация завершена ===")

if __name__ == "__main__":
    main()