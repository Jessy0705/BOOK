import service


def never_called(description):
    raise AssertionError("空白描述不應該呼叫 AI")


def test_empty_description():
    assert service.publish("   ", never_called) == "請輸入刊登內容。"