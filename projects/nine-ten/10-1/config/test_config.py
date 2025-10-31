import os
from datetime import datetime


class TestConfig:
    BASE_URL = "file:///" + os.path.abspath("login_page.html").replace("\\", "/")
    BROWSER = "chrome"
    HEADLESS = False  # 设置为 False 可以看到浏览器操作
    TIMEOUT = 10
    REPORT_PATH = os.path.join(os.path.dirname(__file__), "../reports/")

    @staticmethod
    def get_report_filename():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"test_report_{timestamp}.html"