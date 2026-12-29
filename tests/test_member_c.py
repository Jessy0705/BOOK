import ai
import service


def test_description_too_long():
    long_text = "微積分" * 100  # 超過 200 字
    assert service.publish(long_text, ai.fake_ai) == "描述太長，請在 200 字以內。"


def test_missing_price_with_fake_ai():
    result = service.publish("微積分課本良好", ai.fake_ai)
    assert result == "請寫出 1 到 2000 元的價格。"