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

def add_assignment(title, due_date):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    
    cursor.execute(
        "INSERT INTO assignments (title, due_date, created_at) VALUES (?, ?, ?)",
        (title, due_date, now)
    )
    conn.commit()
    conn.close()
    print(f"成功添加作业：{title}，截止日期：{due_date}")

def list_assignments():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT title, due_date FROM assignments ORDER BY due_date ASC")
    results = cursor.fetchall()
    conn.close()
    return results