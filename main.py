import sys
import datetime
import sqlite3
from bot import send_message
from database import init_db, add_assignment, list_assignments
def show_help():
    print("""
    作业提醒(MVP版)
用法:
     python main.py init
     python main.py add "作业名" "日期"
     python main.py list
     """)
def main():
    if len(sys.argv) < 2:
        show_help()
        return
    command = sys.argv[1]
    if command == "init":
        init_db()
    elif command == "add":
        if len(sys.argv) >= 4:
            task_name = sys.argv[2]
            due_date = sys.argv[3]
            add_assignment(task_name, due_date)
        else:
            print("错误,格式不对.应为 python main.py add '作业名' '日期'")
    elif command == "list":
        try:
            tasks = list_assignments()
            if not tasks:
                print("当前无作业")
            else:
                print("\n---作业清单---")
            for task, date in tasks:
                print(f"{date} | {task}")
            print("--------------------\n")
        except sqlite3.OperationalError:
            print("检测到数据库或表不存在,正在为您自动初始化...")
            init_db()
            print("初始化完成,请重新输入命令")
    elif command == "remind":
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        tasks = list_assignments()
        today_tasks = [t[0] for t in tasks if t[1] == today]
        if len(today_tasks) > 0:
            msg = "今天有以下作业要交: \n"
            for t in today_tasks:
                msg += f"- {t}\n"
            send_message(msg)
            print("飞书提醒已发送")
        else:
            print("今天没有任何作业到期")
    else:
        print("未知命令,请重新输入")
        show_help()
if __name__ == "__main__":
    main() 
    
