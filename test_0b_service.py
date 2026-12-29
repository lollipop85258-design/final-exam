import service


def fake_ai(prompt: str) -> str:
    return "一餐|5|正面"


def test_add_review_thanks_message(tmp_path):
    db_file = tmp_path / "test_reviews.db"
    result = service.add_review("一餐的餐點很好吃", ask=fake_ai, db_path=str(db_file))
    assert result["ok"] is True
    assert "謝謝你的回饋！" in result["message"]