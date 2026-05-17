from interfaces import Displayable, PriceCalculable
from models import Book, PrintedBook, Ebook

def print_all_info(items: list[Displayable]) -> None:
    print("--- Информация об объектах ---")
    for item in items:
        print(item.get_info())

def total_price(items: list[PriceCalculable]) -> float:
    return sum(item.get_final_price() for item in items)

def main():
    print("\n- 1. Создание объектов -")
    b = Book("Война и мир", "Лев Толстой", 1869, 1225, 450.0)
    pb = PrintedBook("Анна Каренина", "Лев Толстой", 1877, 864, 400.0,
                     weight_kg=0.85, shipping_cost=150.0)
    eb = Ebook("Преступление и наказание", "Фёдор Достоевский", 1866, 672, 320.0,
               file_format="EPUB", file_size_mb=2.5)

    print("\n- 2. Вызов get_info() (интерфейс Displayable) -")
    for obj in [b, pb, eb]:
        print(f"  {obj.get_info()}")

    print("\n- 3. Вызов get_final_price() (интерфейс PriceCalculable) -")
    for obj in [b, pb, eb]:
        print(f"  {obj.title}: {obj.get_final_price():.2f} руб.")

    print("\n- 4. Универсальная функция print_all_info -")
    print_all_info([b, pb, eb])

    print("\n- 5. Универсальная функция total_price -")
    summ = total_price([b, pb, eb])
    print(f"  Общая стоимость всех книг: {summ:.2f} руб.")

    print("\n- 6. Проверка isinstance -")
    print(f"  Book реализует Displayable? {isinstance(b, Displayable)}")
    print(f"  PrintedBook реализует PriceCalculable? {isinstance(pb, PriceCalculable)}")
    print(f"  Ebook реализует оба интерфейса? {isinstance(eb, Displayable) and isinstance(eb, PriceCalculable)}")

    print("\n- 7. Демонстрация полиморфизма в списке -")
    items = [b, pb, eb]
    for item in items:
        print(f"  {item.__class__.__name__}: {item.get_info()} -> цена {item.get_final_price():.2f}")

    print("\n- 8. Проверка валидации -")
    try:
        bad = PrintedBook("", "Автор", 2000, 100, 50, weight_kg=-1, shipping_cost=0)
    except ValueError as e:
        print(f"  Ошибка печатной книги: {e}")
    try:
        bad = Ebook("Фейк", "Автор", 2000, 100, 50, file_format="", file_size_mb=1)
    except ValueError as e:
        print(f"  Ошибка электронной книги: {e}")

    print("\n=== Демонстрация завершена ===")

if __name__ == "__main__":
    main()
    