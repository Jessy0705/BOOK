"""AI 呼叫與解讀。"""
import os
import re

import config


def _prompt():
    return (
        "你負責整理二手教科書刊登資料。只回一行，格式為：書名|類別|書況|價格\n"
        f"類別只能是：{'、'.join(config.CATEGORIES)}、{config.UNKNOWN}。"
        "看得出科目但不屬於前幾類時填「其他」，無法判斷填「未知」。\n"
        f"書況只能是：{'、'.join(config.CONDITIONS)}、{config.UNKNOWN}。\n"
        "價格只寫阿拉伯數字，照使用者寫的金額，不可自行估價。\n"
        "書名沒寫時填「未知」，描述中沒有寫價格時，價格寫 0。不要任何其他文字。\n"
        "例如：微積分|數學|良好|300"
    )


def parse_reply(reply):
    """把 AI 回覆整理成欄位；格式不對就丟出 ValueError。"""
    parts = [p.strip() for p in (reply or "").strip().split("|")]
    if len(parts) != 4 or "\n" in reply.strip():
        raise ValueError("AI 回覆格式不正確")
    title, category, condition, price = parts
    return {
        "title": title,
        "category": category if category in config.CATEGORIES else config.UNKNOWN,
        "condition": condition if condition in config.CONDITIONS else config.UNKNOWN,
        "price": price,
    }


def groq_ai(description):
    from groq import Groq

    client = Groq(api_key=os.environ["GROQ_API_KEY"], timeout=20)
    response = client.chat.completions.create(
        model=config.MODEL,
        messages=[
            {"role": "system", "content": _prompt()},
            {"role": "user", "content": description},
        ],
        temperature=0,
        reasoning_effort="low",
    )
    return parse_reply(response.choices[0].message.content)


def fake_ai(description):
    """不連網的假 AI，用簡單關鍵字判斷，供測試用。"""
    keywords = {"微積分": "數學", "Python": "程式設計", "管理": "管理", "通識": "通識"}
    title = next((k for k in keywords if k in description), config.UNKNOWN)
    condition = next((c for c in config.CONDITIONS if c in description), config.UNKNOWN)
    price = re.search(r"(-?\d+(?:\.\d+)?)\s*元", description)
    return parse_reply("|".join([
        title,
        keywords.get(title, config.UNKNOWN),
        condition,
        price.group(1) if price else config.UNKNOWN,
    ]))


def get_ai():
    return fake_ai if os.environ.get("USE_FAKE_AI") == "1" else groq_ai
