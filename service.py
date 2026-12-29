from config import DB_PATH, MAX_COMMENT_LENGTH, RESTAURANTS
import ai_parser
import repository


def _result(ok, message, review_id=None):
    return {"ok": ok, "message": message, "id": review_id}


def add_review(comment, ask, db_path=DB_PATH):
    if comment is None or comment.strip() == "":
        return _result(False, "請輸入評論內容。")
    if len(comment) > MAX_COMMENT_LENGTH:
        return _result(False, f"評論太長，請在 {MAX_COMMENT_LENGTH} 字以內。")
    try:
        raw_reply = ask(ai_parser.build_prompt(comment))
    except Exception:
        return _result(False, "AI 暫時無法回應，請稍後再試。")

    parsed = ai_parser.parse_reply(raw_reply, comment)
    if parsed["restaurant"] == "未知":
        rest_hint = "、".join(RESTAURANTS)
        return _result(False, f"請說明是哪一間餐廳（例如：{rest_hint}）。")

    repository.init_db(db_path)
    new_id = repository.add_review(
        comment.strip(),
        parsed["restaurant"],
        parsed["score"],
        parsed["sentiment"],
        db_path=db_path,
    )
    msg = f"已收到第 {new_id} 則評論：{parsed['restaurant']} {parsed['score']} 分（{parsed['sentiment']}）。謝謝你的回饋！"
    return _result(True, msg, review_id=new_id)


def list_stats(db_path=DB_PATH):
    repository.init_db(db_path)
    raw_stats = repository.get_restaurant_stats(db_path)
    order_map = {name: idx for idx, name in enumerate(RESTAURANTS)}

    with_reviews = []
    without_reviews = []
    for item in raw_stats:
        if item["count"] > 0 and item["avg_raw"] is not None:
            avg_val = round(item["avg_raw"], 1)
            with_reviews.append(
                {
                    "餐廳": item["restaurant"],
                    "評論數": item["count"],
                    "平均評分": avg_val,
                    "正面評論數": item["positive"],
                    "_sort_avg": avg_val,
                    "_order": order_map.get(item["restaurant"], 999),
                }
            )
        else:
            without_reviews.append(
                {
                    "餐廳": item["restaurant"],
                    "評論數": 0,
                    "平均評分": "無",
                    "正面評論數": 0,
                    "_order": order_map.get(item["restaurant"], 999),
                }
            )

    with_reviews.sort(key=lambda x: (-x["_sort_avg"], -x["評論數"], x["_order"]))
    without_reviews.sort(key=lambda x: x["_order"])

    final_rows = []
    for row in with_reviews + without_reviews:
        final_rows.append(
            {
                "餐廳": row["餐廳"],
                "評論數": row["評論數"],
                "平均評分": row["平均評分"],
                "正面評論數": row["正面評論數"],
            }
        )
    return final_rows