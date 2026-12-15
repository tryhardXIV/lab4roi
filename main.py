import psycopg2
from getpass import getpass

conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="bookstore",
    user="postgres",
    password=getpass("Пароль PostgreSQL: ")
)

cursor = conn.cursor()


def show_books():
    cursor.execute("""
        SELECT b.id, b.title, a.full_name, b.price, b.stock
        FROM books b
        JOIN authors a ON b.author_id = a.id
        ORDER BY b.id
    """)

    for book in cursor.fetchall():
        print(*book, sep=" | ")


def add_book():
    title = input("Назва книги: ")
    author_id = int(input("ID автора: "))
    category_id = int(input("ID категорії: "))
    price = float(input("Ціна: "))
    stock = int(input("Кількість: "))

    cursor.execute("""
        INSERT INTO books
        (title, author_id, category_id, price, stock)
        VALUES (%s, %s, %s, %s, %s)
    """, (title, author_id, category_id, price, stock))

    conn.commit()
    print("Книгу додано!")


def update_book():
    book_id = int(input("ID книги: "))
    price = float(input("Нова ціна: "))
    stock = int(input("Нова кількість: "))

    cursor.execute("""
        UPDATE books
        SET price = %s, stock = %s
        WHERE id = %s
    """, (price, stock, book_id))

    print("Книгу оновлено!" if cursor.rowcount else "Книгу не знайдено.")
    conn.commit()


def delete_book():
    book_id = int(input("ID книги: "))

    cursor.execute(
        "DELETE FROM books WHERE id = %s",
        (book_id,)
    )

    print("Книгу видалено!" if cursor.rowcount else "Книгу не знайдено.")
    conn.commit()


while True:
    print("\n=== КНИЖКОВИЙ МАГАЗИН ===")
    print("1. Переглянути книги")
    print("2. Додати книгу")
    print("3. Редагувати книгу")
    print("4. Видалити книгу")
    print("0. Вихід")

    choice = input("Оберіть дію: ")

    try:
        if choice == "1":
            show_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            update_book()
        elif choice == "4":
            delete_book()
        elif choice == "0":
            break
        else:
            print("Невірний вибір!")
    except Exception as e:
        conn.rollback()
        print("Помилка:", e)

cursor.close()
conn.close()