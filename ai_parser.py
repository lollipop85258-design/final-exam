import os
import re
from config import MODEL, RESTAURANTS, SENTIMENTS


def build_prompt(comment):
    rest_str = "、".join(RESTAURANTS)
    sent_str = "、".join(SENTIMENTS)
    return (
        f"請分析以下校園餐廳評論，並只回傳一行，三個欄位用直線符號 | 隔開："
        f"餐廳|評分|情緒。\n"
        f"餐廳必須從以下選擇（不知道就填「未知」）：{rest_str}\n"
        f"評分必須是 1 到 5 的整數。\n"
        f"情緒必須從以下選擇：{sent_str}\n"
        f"評論同時有優點和缺點時，情緒判為中立。\n"
        f"例如：二餐|4|正面\n\n"
        f"評論：{comment}"
    )


def parse_reply(reply_text, raw_comment=""):
    text = (reply_text or "").strip().splitlines()[0] if (reply_text or "").strip() else ""
    parts = [p.strip() for p in text.split("|")]
    restaurant = parts[0] if len(parts) >= 1 else "未知"
    score_raw = parts[1] if len(parts) >= 2 else ""
    sentiment = parts[2] if len(parts) >= 3 else "中立"

    if restaurant not in RESTAURANTS:
        restaurant = "未知"
    if re.fullmatch(r"[1-5]", score_raw):
        score = int(score_raw)
    else:
        score = 3
    if sentiment not in SENTIMENTS:
        sentiment = "中立"

    return {
        "restaurant": restaurant,
        "score": score,
        "sentiment": sentiment,
    }


def make_groq_ask(model=MODEL):
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")
    from groq import Groq
    client = Groq(api_key=api_key)

    def ask(prompt):
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )
        return resp.choices[0].message.content or ""

    return ask


def make_fake_ask(reply):
    def ask(prompt):
        return reply

    return ask