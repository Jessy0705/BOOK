import pytest

import ai
import config
import service


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_FILE", str(tmp_path / "test.db"))
    service.init()


def test_price_too_high():
    message = service.publish("微積分課本，賣 2001 元", ai.fake_ai)
    assert message == "請寫出 1 到 2000 元的價格。"