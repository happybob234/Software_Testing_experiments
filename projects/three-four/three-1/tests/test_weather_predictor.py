import pytest
from weather_predictor import predict_tomorrow


class TestWeatherPredictor:
    @pytest.mark.parametrize("temp,humidity,expected", [
        (31, 71, "雷阵雨"),
        (26, 49, "晴转多云"),
        (20, 60, "阴天"),
        (32, 50, "阴天"),
        (25, 45, "阴天"),
        (35, 80, "雷阵雨"),
        (28, 40, "晴转多云"),
        (15, 30, "阴天")
    ])
    def test_predict_tomorrow_normal_cases(self, temp, humidity, expected):
        assert predict_tomorrow(temp, humidity) == expected

    @pytest.mark.parametrize("temp,humidity", [
        (-5, 50),
        (25, -10),
        (-1, -1)
    ])
    def test_predict_tomorrow_negative_values(self, temp, humidity):
        with pytest.raises(ValueError, match="不能为负数"):
            predict_tomorrow(temp, humidity)

    @pytest.mark.parametrize("temp,humidity", [
        ("30", 50),
        (25, "60"),
        ([], 50),
        (25, {})
    ])
    def test_predict_tomorrow_invalid_types(self, temp, humidity):
        with pytest.raises(ValueError, match="必须是数字"):
            predict_tomorrow(temp, humidity)

    def test_predict_tomorrow_high_humidity(self):
        with pytest.raises(ValueError, match="湿度不能超过100%"):
            predict_tomorrow(25, 150)