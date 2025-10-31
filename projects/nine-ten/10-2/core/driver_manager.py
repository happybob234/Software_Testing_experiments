from config.browsers import BrowserConfig
from config.environments import EnvironmentConfig
from data.test_data import TestDataManager
import os
import time


class DriverManager:
    """统一的驱动管理器"""

    def __init__(self, browser='chrome', environment='test'):
        self.browser_config = BrowserConfig(browser)
        self.env_config = EnvironmentConfig(environment)
        self.data_manager = TestDataManager(environment)
        self.driver = None

        print(f"🎯 初始化测试配置:")
        print(f"   浏览器: {self.browser_config.get_browser_info()['name']}")
        print(f"   环境: {self.env_config.config['name']}")

    def start_driver(self):
        """启动浏览器驱动"""
        if self.driver:
            return self.driver

        try:
            self.driver = self.browser_config.create_driver()

            # 设置浏览器指纹
            if 'chrome' in self.browser_config.browser:
                self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

            return self.driver

        except Exception as e:
            print(f"❌ 驱动启动失败: {e}")
            raise

    def navigate_to(self, path='/'):
        """导航到指定路径"""
        if not self.driver:
            self.start_driver()

        full_url = self.env_config.base_url + path
        print(f"🌐 导航到: {full_url}")
        self.driver.get(full_url)
        return self.driver

    def take_screenshot(self, name):
        """截图"""
        if not self.driver:
            return None

        screenshots_dir = os.path.join(os.getcwd(), 'screenshots')
        os.makedirs(screenshots_dir, exist_ok=True)

        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(screenshots_dir, filename)

        self.driver.save_screenshot(filepath)
        print(f"📸 截图保存: {filepath}")
        return filepath

    def execute_script(self, script, *args):
        """执行 JavaScript 脚本"""
        if not self.driver:
            return None

        return self.driver.execute_script(script, *args)

    def wait_for_element(self, timeout=10):
        """设置元素等待时间"""
        if self.driver:
            self.driver.implicitly_wait(timeout)

    def quit_driver(self):
        """退出浏览器驱动"""
        if self.driver:
            self.driver.quit()
            self.driver = None
            print("🔚 浏览器已关闭")

    def get_session_info(self):
        """获取会话信息"""
        if not self.driver:
            return {}

        return {
            'browser': self.browser_config.get_browser_info(),
            'environment': self.env_config.config,
            'current_url': self.driver.current_url,
            'title': self.driver.title,
            'window_size': self.driver.get_window_size()
        }