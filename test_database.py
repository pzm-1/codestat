import pytest
import os
import sqlite3
from database import init_db, add_assignment, list_assignments
@pytest.fixture(autouse=True)
def clean_db():
    if os.path.exists("work.db"):
        os.remove("work.db")
    yield
    if os.path.exists("work.db"):
        os.remove("work.db")
def test_add_and_list():
    init_db()
    add_assignment("高数", "2026-12-03")
    add_assignment("单词", "2026-12-01")
    results = list_assignments()
    assert len(results) == 2
    assert results[0][0] == "单词"
    assert results[1][0] == "高数"
def test_empty_db():
    init_db()
    results = list_assignments()
    assert len(results) == 0