import unittest
import pytest
from core.driver_manager import DriverManager
from data.test_data import TestDataManager


class TestBase(unittest.TestCase):
    """测试基类"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.driver_manager = None
        self.data_manager = None

    def setUp(self, browser='chrome', environment='test'):
        """测试前置设置"""
        self.driver_manager = DriverManager(browser, environment)
        self.data_manager = TestDataManager(environment)

        self.driver = self.driver_manager.start_driver()
        self.env_config = self.driver_manager.env_config

        print(f"\n开始测试: {self._testMethodName}")
        print(f"运行环境: {environment}")
        print(f"浏览器: {browser}")

    def tearDown(self):
        """测试后置清理"""
        if hasattr(self, 'driver_manager') and self.driver_manager:
            # 如果测试失败，截图
            if hasattr(self, '_outcome') and any(self._outcome.result.failures):
                test_name = self._testMethodName
                screenshot_path = self.driver_manager.take_screenshot(f"FAIL_{test_name}")
                print(f"测试失败截图: {screenshot_path}")

            self.driver_manager.quit_driver()

        print(f"测试结束: {self._testMethodName}\n")

    def navigate_to_url(self, path='/'):
        """导航到指定URL"""
        full_url = self.env_config.base_url + path
        self.driver.get(full_url)
        print(f"导航到: {full_url}")

    def get_test_data(self, data_key, default=None):
        """获取测试数据"""
        return self.data_manager.get_environment_data().get(data_key, default)