import sqlite3
import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "data.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER,
            title TEXT NOT NULL,
            due_date TEXT NOT NULL,
            done INTEGER DEFAULT 0,
            created_at TEXT,
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    """)
    
    conn.commit()
    conn.close()
    print(" 数据库及双表初始化成功！")

def add_assignment(course_id, title, due_date):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute(
        "INSERT INTO assignments (course_id, title, due_date, created_at) VALUES (?, ?, ?, ?)",
        (course_id, title, due_date, now)
    )
    conn.commit()
    conn.close()
    print(f"成功添加作业：{title}（课程ID: {course_id}）")

def list_assignments():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT courses.name, assignments.title, assignments.due_date 
        FROM assignments
        LEFT JOIN courses ON assignments.course_id = courses.id
        ORDER BY assignments.due_date ASC
    """)
    results = cursor.fetchall()
    conn.close()
    return results

def add_course(course_name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO courses (name) VALUES (?)", (course_name,))
    conn.commit()
    conn.close()
    print(f"成功添加课程：{course_name}")

def list_courses():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM courses")
    results = cursor.fetchall()
    conn.close()
    return results   