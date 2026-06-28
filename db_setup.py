import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# ---------------- USERS TABLE ----------------
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT,
    role TEXT
)
""")

cursor.executemany('INSERT INTO users VALUES (?, ?, ?, ?)', [
    (1, 'admin', 'admin123', 'admin'),

    (2, 'Vaishnavi', 'pass123', 'user'),
    (3, 'Ritika', 'pass456', 'user'),
    (4, 'Ananya', 'alice123', 'user'),
    (5, 'Rohan', 'bob123', 'user'),
    (6, 'Priya', 'priya123', 'user'),
    (7, 'Arjun', 'arjun123', 'user'),
    (8, 'Kavya', 'kavya123', 'user'),
    (9, 'Siddharth', 'sid123', 'user'),
    (10, 'Meera', 'meera123', 'user'),
    (11, 'Rahul', 'rahul123', 'user'),
    (12, 'Neha', 'neha123', 'user'),
    (13, 'Aditya', 'adi123', 'user'),
    (14, 'Aman', 'aman123', 'user'),
    (15, 'Pooja', 'pooja123', 'user'),
    (16, 'Nikhil', 'nikhil123', 'user'),
    (17, 'Deepak', 'deepak123', 'user'),
    (18, 'Sneha', 'sneha123', 'user'),
    (19, 'Yash', 'yash123', 'user'),
    (20, 'Tanvi', 'tanvi123', 'user'),
    (21, 'Harsh', 'harsh123', 'user'),
    (22, 'Komal', 'komal123', 'user'),
    (23, 'Tejas', 'tejas123', 'user'),
    (24, 'Payal', 'payal123', 'user'),
    (25, 'Manoj', 'manoj123', 'user')
])

# ---------------- PRODUCTS TABLE ----------------
cursor.execute("DROP TABLE IF EXISTS products")
cursor.execute("""
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    category TEXT
)
""")

cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?)', [
    (101, 'Laptop Dell Inspiron', 55000, 'Electronics'),
    (102, 'HP Pavilion Laptop', 60000, 'Electronics'),
    (103, 'MacBook Air M2', 95000, 'Electronics'),
    (104, 'iPhone 14', 75000, 'Electronics'),
    (105, 'Samsung Galaxy S23', 65000, 'Electronics'),
    (106, 'OnePlus Nord CE', 25000, 'Electronics'),
    (107, 'Sony Headphones', 5000, 'Electronics'),
    (108, 'Boat Bluetooth Speaker', 3000, 'Electronics'),
    (109, 'Logitech Mouse', 1200, 'Electronics'),
    (110, 'Mechanical Keyboard', 2500, 'Electronics'),
    (111, 'Lenovo Tablet', 18000, 'Electronics'),
    (112, 'Smart TV 43 inch', 35000, 'Electronics'),
    (113, 'Smart Watch', 4000, 'Electronics'),
    (114, 'Power Bank 20000mAh', 2000, 'Electronics'),
    (115, 'USB Type-C Cable', 500, 'Electronics')
])

conn.commit()
conn.close()

print("✅ Database Created Successfully with Extended Users & Products!")