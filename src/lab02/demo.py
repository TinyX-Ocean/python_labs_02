from model import Book
from collection import Library


def main():
    print("\n- 1. Создание книг -")
    book1 = Book("Война и мир", "Лев Толстой", 1869, 1225, 450.0)
    book2 = Book("Преступление и наказание", "Фёдор Достоевский", 1866, 672, 320.0)
    book3 = Book("Анна Каренина", "Лев Толстой", 1877, 864, 400.0)
    book4 = Book("Идиот", "Фёдор Достоевский", 1869, 640, 350.0)

    print("\n- 2. Добавление книг в коллекцию -")
    lib = Library()
    lib.add(book1)
    lib.add(book2)
    lib.add(book3)
    lib.add(book4)
    print("Книги добавлены.")

    print("\n- 3. Вывод всех книг (get_all) -")
    for b in lib.get_all():
        print(f"  {b.title} - {b.author}")

    print("\n- 4. Вывод коллекции через print(lib) -")
    print(lib)

    print("\n- 5. Удаление книги 'Идиот' -")
    lib.remove(book4)
    print(lib)

    print("\n- 6. Коллекция после удаления -")
    print(lib)

    print("\n- 7. Поиск по названию 'Война и мир' -")
    found = lib.find_by_title("Война и мир")
    print(f"Результат: {found.title if found else 'Не найдено'}")

    print("\n- 8. Поиск книг автора 'Лев Толстой' -")
    for b in lib.find_by_author("Лев Толстой"):
        print(f"  {b.title} ({b.year})")

    print(f"\n- 9. Количество книг: len(lib) = {len(lib)} -")

    print("\n- 10. Итерация по коллекции (for book in lib) -")
    for book in lib:
        print(f"  {book.title}")

    print("\n- 11. Попытка добавить дубликат (уже есть) -")
    try:
        lib.add(book1)
    except ValueError as e:
        print(f"Ошибка: {e}")

    print("\n- 12. Попытка добавить объект неверного типа -")
    try:
        lib.add("строка")
    except TypeError as e:
        print(f"Ошибка: {e}")

    print("\n- 13. Попытка удалить отсутствующую книгу -")
    fake = Book("Фейк", "Никто", 2000, 100, 10)
    try:
        lib.remove(fake)
    except ValueError as e:
        print(f"Ошибка: {e}")

    print("\n=== Демонстрация завершена ===")


if __name__ == "__main__":
    main()