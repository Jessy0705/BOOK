import pytest

import ai
import config
import service


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_FILE", str(tmp_path / "test.db"))
    service.init()


def test_cannot_sell_twice():
    service.publish("微積分課本，賣 300 元", ai.fake_ai)
    assert service.sell("1") == "1 號已標記為售出。"
    assert service.sell("1") == "1 號已經售出了。"
