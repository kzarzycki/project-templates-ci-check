from ci_check import hello


def test_hello():
    assert hello() == "hello from ci-check"
