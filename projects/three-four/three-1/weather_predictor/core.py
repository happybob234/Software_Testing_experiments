def predict_tomorrow(temp_today, humidity):
    if not isinstance(temp_today, (int, float)) or not isinstance(humidity, (int, float)):
        raise ValueError("温度和湿度必须是数字")

    if temp_today < 0 or humidity < 0:
        raise ValueError("温度和湿度不能为负数")

    if humidity > 100:
        raise ValueError("湿度不能超过100%")

    if temp_today > 30 and humidity > 70:
        return "雷阵雨"
    elif temp_today > 25 and humidity < 50:
        return "晴转多云"
    else:
        return "阴天"