import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

def connect_db():
    return sqlite3.connect("learnx.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def register_student(name, email, password):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        hashed_password = generate_password_hash(password)

        cursor.execute(
            "INSERT INTO students (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )

        conn.commit()
        return True, "Registration Successful"

    except sqlite3.IntegrityError:
        return False, "Email Already Exists"

    finally:
        conn.close()

def login_student(email, password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM students WHERE email = ?",
        (email,)
    )

    result = cursor.fetchone()
    conn.close()

    if result and check_password_hash(result[0], password):
        return True

    return False