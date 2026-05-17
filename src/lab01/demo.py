from model import Book

def main():
    
    print("\n- 1. Создание книг -")
    book1 = Book("Война и мир", "Лев Толстой", 1869, 1225, 450.0)
    book2 = Book("Преступление и наказание", "Фёдор Достоевский", 1866, 672, 320.0)
    book3 = Book("Анна Каренина", "Лев Толстой", 1877, 864, 400.0)

    print("\n- 2. Вывод через print (__str__) -")
    print(book1)
    print(book2)

    print("\n- 3. Вывод __repr__ -")
    print(repr(book1))
    print(repr(book2))

    print("\n- 4. Бизнес-метод 1: is_long() -")
    print(f"'{book1.title}' толстая? {book1.is_long()}")
    print(f"'{book2.title}' толстая? {book2.is_long(500)}")

    print("\n- 5. Бизнес-метод 2: apply_discount() -")
    print(f"Цена до скидки: {book1.price:.2f}")
    book1.apply_discount(10)
    print(f"Цена после скидки 10%: {book1.price:.2f}")

    print("\n- 6. Setter для price с валидацией -")
    try:
        book1.price = -100
    except ValueError as e:
        print(f"Ошибка (отрицательная цена): {e}")
    book1.price = 500.0
    print(f"Цена успешно изменена на {book1.price:.2f}")

    print("\n- 7. Сравнение книг (__eq__) -")
    book1_copy = Book("Война и мир", "Лев Толстой", 1869, 999, 450.0)
    print(f"book1 == book1_copy? {book1 == book1_copy}")   # True
    print(f"book1 == book2? {book1 == book2}")             # False

    print("\n- 8. Классовый атрибут (счетчик книг) -")
    print(f"Доступ через класс: Book._total_books_created = {Book._total_books_created}")
    print(f"Доступ через экземпляр: book1._total_books_created = {book1._total_books_created}")
    book4 = Book("Идиот", "Фёдор Достоевский", 1869, 640, 350.0)
    print(f"После создания 4-й книги: Book._total_books_created = {Book._total_books_created}")
    print(f"Через метод класса: {Book.get_total_books_created()}")

    print("\n- 9. Проверка валидации (некорректные данные) -")
    try:
        bad_book = Book("", "Пушкин", 2020, 100, 10)
    except (TypeError, ValueError) as e:
        print(f"Ошибка (пустое название): {e}")

    try:
        bad_book = Book("Евгений Онегин", "Пушкин", 3000, 200, 20)
    except (TypeError, ValueError) as e:
        print(f"Ошибка (год вне диапазона): {e}")

    try:
        bad_book = Book("Евгений Онегин", "Пушкин", 1833, -100, 30)
    except (TypeError, ValueError) as e:
        print(f"Ошибка (отрицательные страницы): {e}")

    try:
        bad_book = Book("Евгений Онегин", "Пушкин", 1833, 200, -50)
    except (TypeError, ValueError) as e:
        print(f"Ошибка (отрицательная цена): {e}")

    print("\n=== Демонстрация завершена ===")

if __name__ == "__main__":
    main()