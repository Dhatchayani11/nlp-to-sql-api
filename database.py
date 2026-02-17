import sqlite3

def init_db():
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        department TEXT,
        salary INTEGER
    )
    """)

    cursor.execute("DELETE FROM employees")

    cursor.executemany("""
        INSERT INTO employees (name, department, salary)
        VALUES (?, ?, ?)
    """, [
        ("Alice", "Engineering", 90000),
        ("Bob", "Engineering", 120000),
        ("Charlie", "HR", 60000),
        ("David", "HR", 75000)
    ])

    conn.commit()
    conn.close()
