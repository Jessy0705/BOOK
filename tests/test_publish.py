import pytest

import ai
import config
import service


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_FILE", str(tmp_path / "test.db"))
    service.init()


def test_publish_success():
    message = service.publish("微積分課本良好，賣 300 元", ai.fake_ai)
    assert message == "已刊登 1 號：微積分（數學，良好，300 元）。請於 7 天內與買家面交。"