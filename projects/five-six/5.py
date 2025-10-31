import pytest
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a/b

#测试用例
class TestCalculator:
    def test_add(self):
        assert add(2,3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(-3, -2) == -5
    def test_subtract(self):
        assert subtract(3,2) == 1
        assert subtract(0, 4) == -4
        assert subtract(-2, -3) == 1
        assert subtract(10, 0) == 10
    def test_multiply(self):
        assert multiply(3,2) == 6
        assert multiply(-2, 3) == -6
        assert multiply(0, 10) == 0
        assert multiply(-2, -3) == 6
    def test_divide(self):
        assert divide(6,3) == 2
        assert divide(-6, 3) == -2
        assert divide(5, 2) == 2.5
        assert divide(-9, -3) == 3
    def test_divide_by_zero(self):
        with pytest.raises(ValueError) as excinfo:
            divide(5,0)
        assert "除数不能为零" in str(excinfo.value)