# Лабораторна робота №4. Розробка реляційної бази даних з простою інтеграцією

## Загальна інформація

Здобувач освіти: Циплюк Дмитро

Група: ІПЗ-31

СУБД: PostgreSQL 17 (pgAdmin 4)

Предметна область: система обліку книжкового магазину

Обраний рівень складності: 1

## Мета роботи

Здобути практичні навички проєктування реляційної бази даних, створення нормалізованої структури таблиць, реалізації бази даних у PostgreSQL та інтеграції з консольним застосунком мовою Python.

## Виконання завдань

### Рівень 1

#### 1. Вибір та аналіз предметної області

Для виконання лабораторної роботи обрано систему обліку книжкового магазину.

База даних призначена для зберігання інформації про книги, авторів, категорії, покупців та замовлення.

Основними функціями системи є перегляд асортименту книг, облік їх вартості та кількості, додавання, редагування і видалення записів.

#### 2. Підключення до PostgreSQL

Для роботи з базою даних використано PostgreSQL 17 та графічне середовище pgAdmin 4.

<img width="978" height="727" alt="image" src="https://github.com/user-attachments/assets/e73aaf61-cc8d-4f55-89ed-df27fd1e58ad" />


Виконано підключення до локального сервера PostgreSQL та створено базу даних `bookstore`.

Для виконання SQL-запитів використано інструмент Query Tool.

<img width="978" height="1249" alt="image" src="https://github.com/user-attachments/assets/8359d8ff-c37e-4117-b60d-a0e64d53286c" />


#### 3. Створення таблиць

Для інформаційної системи книжкового магазину створено шість таблиць:

- `authors` — автори книг;
- `categories` — категорії книг;
- `books` — інформація про книги;
- `customers` — покупці;
- `orders` — замовлення;
- `order_items` — склад замовлень.

<img width="978" height="457" alt="image" src="https://github.com/user-attachments/assets/6a3642b5-16cd-4a31-ac6d-77580da79b62" />


<img width="978" height="457" alt="image" src="https://github.com/user-attachments/assets/9a866c0f-e895-430c-a2c9-f1c01e31c594" />


Використано первинні та зовнішні ключі, обмеження цілісності та відповідні типи даних.

SQL-код створення таблиць збережено в окремому файлі.

#### 4. Перевірка структури бази даних

Для перевірки створених таблиць використано SQL-запит:

```sql
SELECT table_name, column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public'
ORDER BY table_name, ordinal_position;
```

<img width="978" height="670" alt="image" src="https://github.com/user-attachments/assets/352cb569-f28c-4d8a-9395-35b2e02fa926" />


У результаті отримано перелік таблиць, їхніх стовпців та типів даних.

У базі даних створено 6 таблиць, які загалом містять 24 стовпці.

#### 5. Наповнення бази тестовими даними

За допомогою команди `INSERT INTO` додано тестові записи до всіх таблиць.

<img width="978" height="551" alt="image" src="https://github.com/user-attachments/assets/9c40feb0-e3db-4737-9438-e2df2f31e343" />


Для перевірки кількості записів використано запит:

```sql
SELECT 'authors' AS table_name, COUNT(*) FROM authors
UNION ALL
SELECT 'categories', COUNT(*) FROM categories
UNION ALL
SELECT 'books', COUNT(*) FROM books
UNION ALL
SELECT 'customers', COUNT(*) FROM customers
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items;
```

<img width="978" height="617" alt="image" src="https://github.com/user-attachments/assets/a1601ee4-5ea0-466c-b171-1eb90cbd3e10" />


Усі таблиці містять необхідну кількість тестових записів.

#### 6. Створення концептуальної моделі

За допомогою інструментів pgAdmin 4 створено ER-діаграму бази даних книжкового магазину.

На діаграмі відображено шість сутностей, їхні атрибути, первинні та зовнішні ключі.

<img width="978" height="791" alt="image" src="https://github.com/user-attachments/assets/ac3ff986-3c1e-4c95-b05f-c8a06490b06b" />


Основні зв'язки між таблицями:

- `authors` — `books`: один до багатьох;
- `categories` — `books`: один до багатьох;
- `customers` — `orders`: один до багатьох;
- `orders` — `order_items`: один до багатьох;
- `books` — `order_items`: один до багатьох.

ER-діаграму збережено у форматі PNG.

#### 7. Логічна схема та нормалізація

Розроблено логічну структуру бази даних:

| Таблиця | Атрибути |
|---|---|
| authors | id, full_name, country |
| categories | id, name |
| books | id, title, author_id, category_id, price, stock |
| customers | id, full_name, email, phone |
| orders | id, customer_id, order_date, status |
| order_items | id, order_id, book_id, quantity, unit_price |

Структуру бази даних спроєктовано з урахуванням вимог третьої нормальної форми.

Інформацію про авторів, категорії та покупців винесено в окремі таблиці для зменшення дублювання даних.


#### 8. Створення SQL-запитів

Розроблено п'ять SQL-запитів різної складності для отримання інформації з бази даних.

Використано оператори вибірки, фільтрації, сортування, об'єднання таблиць та агрегатні функції.



<img width="930" height="646" alt="image" src="https://github.com/user-attachments/assets/f0a751a7-aa60-4d25-a496-6aa0b8e82efe" />

У результаті отримано інформацію про 10 замовлень та їхню загальну вартість. Результати відсортовано за спаданням вартості.

#### 9. Підготовка середовища Python

Для розробки консольного застосунку використано Visual Studio Code.

Встановлено бібліотеку `psycopg2-binary` за допомогою команди:

```bash
python -m pip install psycopg2-binary
```

<img width="978" height="409" alt="image" src="https://github.com/user-attachments/assets/e7827756-edd5-4a65-a471-372574ed3ada" />


Бібліотека забезпечує взаємодію Python із базою даних PostgreSQL.

#### 10. Підключення Python до бази даних

Створено файл `main.py` та реалізовано підключення до бази даних:

<img width="978" height="655" alt="image" src="https://github.com/user-attachments/assets/d649f7a2-cbd4-4431-83e2-d6a0a07f2eb6" />


Для безпечного введення пароля використано функцію `getpass`.

Підключення до бази даних виконано успішно.

#### 11. Створення консольного застосунку

Розроблено консольний застосунок для виконання основних операцій CRUD.

Реалізовано меню:

<img width="978" height="664" alt="image" src="https://github.com/user-attachments/assets/f0ffc0b5-19d8-49c9-a1ab-7132d67ba656" />




#### 12. Перегляд книг (Read)

<img width="978" height="664" alt="image" src="https://github.com/user-attachments/assets/93b9c2e3-8994-4d79-98d1-b90941ff1dbd" />


#### 13. Додавання книги (Create)

Для перевірки операції додавання створено тимчасовий тестовий запис:

<img width="835" height="520" alt="image" src="https://github.com/user-attachments/assets/937d2429-552c-461e-b034-b21fae3148d1" />

<img width="978" height="938" alt="image" src="https://github.com/user-attachments/assets/07268dcb-5ccf-4d1c-96d9-4a561a15aa39" />

#### 14. Редагування книги (Update)

<img width="767" height="449" alt="image" src="https://github.com/user-attachments/assets/4969b048-a13f-4d8b-9497-7c7c8d1b2cea" />

<img width="922" height="843" alt="image" src="https://github.com/user-attachments/assets/7f35cbf5-df85-4768-af21-85d9c5bd8a76" />


#### 15. Видалення книги (Delete)

<img width="960" height="1009" alt="image" src="https://github.com/user-attachments/assets/37425466-d2b3-4685-9748-62897b7ff13f" />

## Висновки

Під час виконання лабораторної роботи №4 було розроблено реляційну базу даних книжкового магазину в PostgreSQL.
Створено шість взаємопов'язаних таблиць, розроблено ER-діаграму та логічну схему бази даних. Усі таблиці наповнено тестовими даними загальною кількістю 60 записів.
Розроблено SQL-запити для отримання та аналізу інформації. За допомогою мови Python та бібліотеки psycopg2 створено консольний застосунок для перегляду, додавання, редагування та видалення книг. Усі основні операції застосунку перевірено на практиці.

Самооцінка: 3.
Обґрунтування: виконано основні завдання першого рівня складності, створено функціональну базу даних та консольний застосунок із підтримкою CRUD-операцій.
