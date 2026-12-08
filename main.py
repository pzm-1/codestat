import sys
import sqlite3
import datetime
from database import init_db, add_assignment, list_assignments, add_course, list_courses
from bot import send_message

def show_help():
    print("""
作业提醒
用法:
    python main.py init                                   # 初始化数据库
    python main.py add <课程ID> <作业名> <日期>             # 添加作业 (如: python main.py add 1 "第一章" "2026-12-10")
    python main.py list                                   # 查看所有作业
    python main.py remind                                 # 推送今日到期作业
    """)

def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1]

    if command == "init":
        init_db()
        
    elif command == "add":
        if len(sys.argv) >= 5:
            course_id = sys.argv[2]
            task_name = sys.argv[3]
            due_date = sys.argv[4]
            add_assignment(course_id, task_name, due_date)
        else:
            print(" 错误：正确格式为 python main.py add <课程ID> <作业名> <日期>")
            
    elif command == "list":
        try:
            tasks = list_assignments()
            if not tasks:
                print("当前无作业")
            else:
                print("\n--- 作业清单 ---")
                for course, task, date in tasks:
                 print(f"[{course}] {date} | {task}")
                print("----------------------\n")
        except sqlite3.OperationalError:
            print(" 检测到数据库或表不存在！请先运行 python main.py init")

    elif command == "remind":
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        tasks = list_assignments()
        
        # 过滤今日到期的作业
        today_tasks = [t for t in tasks if t[2] == today]
        
        if len(today_tasks) > 0:
            msg = " 今天有以下作业要交：\n"
            for t in today_tasks:
                msg += f"- [{t[0]}] {t[1]}\n"
            msg += "快去写！！"
            send_message(msg)
            print(" 飞书提醒已发送！")
        else:
            print("今天没有任何作业到期。")

    else:
        print(" 未知命令，请重新输入。")
        show_help()

if __name__ == "__main__":
    main()