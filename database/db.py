import sqlite3

DB_NAME = "database/pizza_orders.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cart_items(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        pizza_name TEXT NOT NULL,

        size TEXT NOT NULL,

        quantity INTEGER NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_history(

        order_id INTEGER PRIMARY KEY AUTOINCREMENT,

        summary TEXT NOT NULL,

        total_amount REAL NOT NULL,

        created_at TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()