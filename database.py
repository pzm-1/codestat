import sqlite3
def init_db():
    conn = sqlite3.connect("work.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            due_date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
    print("数据库初始化成功,表已建好")

def add_assignment(task_name, due_date):
    conn = sqlite3.connect("work.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO assignments (task_name, due_date) VALUES (?, ?)",
        (task_name, due_date)
    )
    conn.commit()
    conn.close()
    print(f"添加成功: {task_name}, 截止日期: {due_date}")

def list_assignments():
    conn = sqlite3.connect("work.db")
    cursor = conn.cursor()
    cursor.execute("SELECT task_name, due_date FROM assignments ORDER BY due_date ASC")
    results = cursor.fetchall()
    conn.close()
    return results
if __name__ == "__main__":
    init_db()
    add_assignment("高数", "2026-12-03")
    print("\n---作业---")
    for task, date in list_assignments():
        print(f"{task} | 截止: {date}")