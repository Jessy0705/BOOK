import pytest

import ai
import config
import service


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_FILE", str(tmp_path / "test.db"))
    service.init()


def test_search_sorted_by_price():
    service.publish("微積分課本，賣 300 元", ai.fake_ai)
    service.publish("Python 課本，賣 100 元", ai.fake_ai)
    message, rows = service.search("全部")
    assert [row[4] for row in rows] == [100, 300]