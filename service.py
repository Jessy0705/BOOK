"""應用邏輯：檢查、訊息、預設值、排序。"""
import re

import config
import db


def init():
    db.init_db()


def publish(description, ask_ai):
    text = (description or "").strip()
    if not text:
        return "請輸入刊登內容。"
    if len(text) > config.MAX_LENGTH:
        return f"描述太長，請在 {config.MAX_LENGTH} 字以內。"
    try:
        book = ask_ai(text)
    except Exception as error:
        print(f"AI 錯誤：{error!r}")
        return "AI 暫時無法回應，請稍後再試。"

    title, category = book["title"], book["category"]
    if title in ("", config.UNKNOWN):
        return "請寫出書名。"
    if category == config.UNKNOWN:
        return "請說明是哪一類的書（例如：程式設計、數學、管理）。"
    price_text = str(book["price"])
    if not (re.fullmatch(r"[0-9]+", price_text)
            and config.MIN_PRICE <= int(price_text) <= config.MAX_PRICE):
        return f"請寫出 {config.MIN_PRICE} 到 {config.MAX_PRICE} 元的價格。"
    price = int(price_text)
    condition = book["condition"]
    if condition == config.UNKNOWN:
        condition = config.DEFAULT_CONDITION

    book_id = db.add(text, title, category, condition, price)
    return f"已刊登 {book_id} 號：{title}（{category}，{condition}，{price} 元）。請於 7 天內與買家面交。"


def search(category):
    """回傳 (訊息, 表格列)。"""
    books = db.unsold(None if category == config.ALL else category)
    books.sort(key=lambda b: (b["price"], b["id"]))
    rows = [[b["id"], b["title"], b["category"], b["condition"], b["price"]] for b in books]
    return ("" if rows else "目前沒有符合的二手書。"), rows


def sell(id_text):
    text = str(id_text or "").strip()
    if not re.fullmatch(r"[0-9]{1,18}", text):
        return "請輸入正確的編號。"
    book_id = int(text)
    book = db.find(book_id)
    if book is None:
        return f"找不到 {book_id} 號刊登。"
    if book["sold"]:
        return f"{book_id} 號已經售出了。"
    db.mark_sold(book_id)
    return f"{book_id} 號已標記為售出。"
