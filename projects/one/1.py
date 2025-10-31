import pytest

def is_prime(n):
    if not isinstance(n, int):
        raise ValueError("输入必须为整数")
    if n <= 0:
        raise ValueError("输入必须为正整数")
    if n == 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def test_prime_numbers():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(19) is True
    assert is_prime(23) is True


def test_non_prime_numbers():
    assert is_prime(1) is False
    assert is_prime(4) is False
    assert is_prime(15) is False
    assert is_prime(9) is False
    assert is_prime(25) is False


def test_invalid_input():
    with pytest.raises(ValueError):
        is_prime(-5)
    with pytest.raises(ValueError):
        is_prime(-1)
    with pytest.raises(ValueError):
        is_prime(3.14)
    with pytest.raises(ValueError):
        is_prime(2.5)
    with pytest.raises(ValueError):
        is_prime(0)