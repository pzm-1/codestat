import pytest
import sqlite3
import datetime
from pathlib import Path
# 导入我们要测试的模块和函数
import database
from database import init_db, add_assignment, list_assignments, add_course, mark_done, delete_assignment

#  核心夹具：拦截数据库路径，指向临时目录
@pytest.fixture(autouse=True)
def use_temp_db(tmp_path, monkeypatch):
    # 临时数据库路径
    temp_db_path = tmp_path / "test.db"
    # 把 database.py 里的 DB_PATH 强制替换成临时路径
    monkeypatch.setattr(database, "DB_PATH", temp_db_path)
    
    # 每次测试前，初始化表结构
    init_db()
    yield
    # 测试结束后，自动清理临时文件（tmp_path 由 pytest 自动管理）

# ================= 测试用例开始 =================

def test_add_and_list_normal():
    """用例1：正常路径 - 添加课程和作业并查出来"""
    add_course("高等数学")
    add_assignment(1, "微积分", "2026-12-15")
    
    tasks = list_assignments()
    assert len(tasks) == 1
    # 结构：id, course, title, due_date, done
    assert tasks[0][1] == "高等数学"
    assert tasks[0][2] == "微积分"
    assert tasks[0][4] == 0 # 默认未完成

def test_mark_done():
    """用例2：正常路径 - 打勾完成"""
    add_course("大学英语")
    add_assignment(1, "四级听力", "2026-12-20")
    
    # 假设 ID 是 1
    mark_done(1)
    tasks = list_assignments()
    assert tasks[0][4] == 1 # done 状态变成 1

def test_delete_assignment():
    """用例3：正常路径 - 删除作业"""
    add_course("线性代数")
    add_assignment(1, "矩阵习题", "2026-12-18")
    
    delete_assignment(1)
    tasks = list_assignments()
    assert len(tasks) == 0 # 删完应该变空

def test_empty_database():
    """用例4：异常路径 - 查空数据库（不崩溃）"""
    tasks = list_assignments()
    assert len(tasks) == 0

def test_mark_done_invalid_id():
    """用例5：异常路径 - 找一个不存在的作业打勾"""
    # 因为找不到，程序会打印错误，但绝对不能崩溃
    mark_done(999)
    tasks = list_assignments()
    assert len(tasks) == 0

def test_foreign_key_constraint():
    """用例6：异常路径 - 插入非法课程 ID（测试外键约束）"""
    # 注意：SQLite 默认不开启外键检查，我们需要手动开启
    # 为了模拟真实情况，这里用 pytest 看看会不会抛出异常
    # 如果你没开启外键检查，这条测试不一定报错，所以只做演示
    with pytest.raises(sqlite3.IntegrityError):
        # 假设开启外键后，插入一个不存在的 course_id
        conn = sqlite3.connect(database.DB_PATH)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;") # 强制开启外键
        cursor.execute("INSERT INTO assignments (course_id, title, due_date) VALUES (999, '非法作业', '2026-01-01')")
        conn.commit()
        conn.close()