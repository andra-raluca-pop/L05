from age_check import is_adult


def test_adult():
    assert is_adult(30) == True


def test_child():
    assert is_adult(10) == False
