-- 1. Виведення всіх книг
SELECT * FROM books;

-- 2. Книги вартістю понад 350 грн
SELECT title, price, stock
FROM books
WHERE price > 350
ORDER BY price DESC;

-- 3. Книги з авторами та категоріями
SELECT b.title, a.full_name, c.name, b.price
FROM books b
JOIN authors a ON b.author_id = a.id
JOIN categories c ON b.category_id = c.id;

-- 4. Кількість книг у кожній категорії
SELECT c.name, COUNT(b.id) AS book_count
FROM categories c
LEFT JOIN books b ON c.id = b.category_id
GROUP BY c.name;

-- 5. Загальна вартість кожного замовлення
SELECT o.id, c.full_name,
       SUM(oi.quantity * oi.unit_price) AS total
FROM orders o
JOIN customers c ON o.customer_id = c.id
JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, c.full_name
ORDER BY total DESC;