import sqlite3


def connect():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT UNIQUE,
            name TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            date TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_student(roll_no, name):
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(roll_no, name) VALUES(?, ?)",
        (roll_no, name)
    )

    conn.commit()
    conn.close()


def get_students():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    conn.close()
    return rows


def mark_attendance(student_id, date, status):
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO attendance(student_id, date, status) VALUES(?, ?, ?)",
        (student_id, date, status)
    )

    conn.commit()
    conn.close()


def get_attendance():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT students.roll_no,
               students.name,
               attendance.date,
               attendance.status
        FROM attendance
        JOIN students
        ON students.id = attendance.student_id
    """)

    rows = cursor.fetchall()

    conn.close()
    return rows


connect()
