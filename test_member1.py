import ai_parser
import service


def test_add_review_success_with_fake_ai(tmp_path):
    db_path = str(tmp_path / "test.db")
    fake_ask = ai_parser.make_fake_ask("二餐|5|正面")
    result = service.add_review("二餐的咖哩飯很好吃", fake_ask, db_path=db_path)
    assert result["ok"] is True
    assert "二餐 5 分（正面）" in result["message"]
    assert "謝謝你的回饋！" in result["message"]


def test_add_review_empty_comment(tmp_path):
    db_path = str(tmp_path / "test.db")
    fake_ask = ai_parser.make_fake_ask("一餐|4|正面")
    result = service.add_review("   ", fake_ask, db_path=db_path)
    assert result["ok"] is False
    assert result["message"] == "請輸入評論內容。"


def test_add_review_too_long(tmp_path):
    db_path = str(tmp_path / "test.db")
    fake_ask = ai_parser.make_fake_ask("一餐|4|正面")
    result = service.add_review("好" * 151, fake_ask, db_path=db_path)
    assert result["ok"] is False
    assert "150 字以內" in result["message"]