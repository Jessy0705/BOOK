"""資料層：所有 SQL。"""
import sqlite3
from contextlib import closing

import config


def _run(sql, params=()):
    with closing(sqlite3.connect(config.DB_FILE)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(sql, params)
            return cursor.fetchall(), cursor.lastrowid


def init_db():
    _run("""CREATE TABLE IF NOT EXISTS listings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT NOT NULL,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        condition TEXT NOT NULL,
        price INTEGER NOT NULL,
        sold INTEGER NOT NULL DEFAULT 0)""")


def add(description, title, category, condition, price):
    return _run(
        "INSERT INTO listings (description, title, category, condition, price) "
        "VALUES (?, ?, ?, ?, ?)",
        (description, title, category, condition, price),
    )[1]


def find(book_id):
    rows, _ = _run("SELECT * FROM listings WHERE id = ?", (book_id,))
    return dict(rows[0]) if rows else None


def unsold(category=None):
    sql, params = "SELECT * FROM listings WHERE sold = 0", ()
    if category is not None:
        sql, params = sql + " AND category = ?", (category,)
    return [dict(r) for r in _run(sql, params)[0]]


def mark_sold(book_id):
    _run("UPDATE listings SET sold = 1 WHERE id = ?", (book_id,))
