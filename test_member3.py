import ai_parser
import service


def test_add_review_with_fake_ai(tmp_path):
    ask = ai_parser.make_fake_ask("二餐|4|正面")
    result = service.add_review(
        "二餐的咖哩飯很好吃",
        ask,
        db_path=str(tmp_path / "test.db"),
    )
    assert result["ok"] is True
    assert "二餐 4 分（正面）" in result["message"]


def test_prompt_neutral_rule():
    prompt = ai_parser.build_prompt("餐點好吃但等很久")
    assert "評論同時有優點和缺點時，情緒判為中立" in prompt