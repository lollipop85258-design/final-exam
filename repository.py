import sqlite3
from config import DB_PATH, RESTAURANTS


def init_db(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            restaurant TEXT NOT NULL,
            score INTEGER NOT NULL,
            sentiment TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def add_review(content, restaurant, score, sentiment, db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    cur = conn.execute(
        "INSERT INTO reviews (content, restaurant, score, sentiment) VALUES (?, ?, ?, ?)",
        (content, restaurant, score, sentiment),
    )
    new_id = cur.lastrowid
    conn.commit()
    conn.close()
    return new_id


def get_restaurant_stats(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        """
        SELECT
            restaurant,
            COUNT(*) AS review_count,
            AVG(score) AS avg_score,
            SUM(CASE WHEN sentiment = '正面' THEN 1 ELSE 0 END) AS positive_count
        FROM reviews
        GROUP BY restaurant
        """
    ).fetchall()
    conn.close()

    by_rest = {
        r[0]: {
            "restaurant": r[0],
            "count": r[1],
            "avg_raw": r[2],
            "positive": r[3] or 0,
        }
        for r in rows
    }

    result = []
    for name in RESTAURANTS:
        if name in by_rest:
            result.append(by_rest[name])
        else:
            result.append(
                {
                    "restaurant": name,
                    "count": 0,
                    "avg_raw": None,
                    "positive": 0,
                }
            )
    return result