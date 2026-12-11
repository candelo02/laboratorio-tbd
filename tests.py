from main import Calculator


def test_sums_2_numbers():
    assert Calculator().suma(2, 2) == 4


def test_sums_negative_numbers():
    assert Calculator().suma(-3, 5) == 2
