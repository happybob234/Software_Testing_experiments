from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


class BrowserConfig:
    """浏览器兼容性处理方案"""

    BROWSERS = {
        'chrome': {
            'name': 'Google Chrome',
            'driver_class': webdriver.Chrome,
            'options_class': ChromeOptions,
            'driver_manager': ChromeDriverManager,
            'default_args': [
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-gpu',
                '--window-size=1920,1080',
                '--disable-blink-features=AutomationControlled',
                '--disable-extensions'
            ]
        },
        'firefox': {
            'name': 'Mozilla Firefox',
            'driver_class': webdriver.Firefox,
            'options_class': FirefoxOptions,
            'driver_manager': GeckoDriverManager,
            'default_args': [
                '--width=1920',
                '--height=1080'
            ]
        },
        'edge': {
            'name': 'Microsoft Edge',
            'driver_class': webdriver.Edge,
            'options_class': EdgeOptions,
            'driver_manager': EdgeChromiumDriverManager,
            'default_args': [
                '--disable-gpu',
                '--window-size=1920,1080'
            ]
        },
        'chrome_headless': {
            'name': 'Chrome Headless',
            'driver_class': webdriver.Chrome,
            'options_class': ChromeOptions,
            'driver_manager': ChromeDriverManager,
            'default_args': [
                '--headless',
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-gpu',
                '--window-size=1920,1080'
            ]
        },
        'firefox_headless': {
            'name': 'Firefox Headless',
            'driver_class': webdriver.Firefox,
            'options_class': FirefoxOptions,
            'driver_manager': GeckoDriverManager,
            'default_args': [
                '--headless',
                '--width=1920',
                '--height=1080'
            ]
        }
    }

    def __init__(self, browser='chrome'):
        self.browser = browser.lower()
        self._validate_browser()
        self.browser_config = self.BROWSERS[self.browser]

    def _validate_browser(self):
        """验证浏览器配置"""
        if self.browser not in self.BROWSERS:
            raise ValueError(f"不支持的浏览器: {self.browser}。可选: {list(self.BROWSERS.keys())}")

    def create_driver(self, additional_args=None):
        """创建浏览器驱动实例"""
        try:
            # 配置浏览器选项
            options = self.browser_config['options_class']()

            # 添加默认参数
            for arg in self.browser_config['default_args']:
                options.add_argument(arg)

            # 添加额外参数
            if additional_args:
                for arg in additional_args:
                    options.add_argument(arg)

            # Chrome 特定配置
            if 'chrome' in self.browser:
                options.add_experimental_option("excludeSwitches", ["enable-automation"])
                options.add_experimental_option('useAutomationExtension', False)

            # 使用 webdriver_manager 自动管理驱动
            driver_manager = self.browser_config['driver_manager']()
            driver_path = driver_manager.install()

            # 创建驱动实例
            driver_class = self.browser_config['driver_class']
            driver = driver_class(executable_path=driver_path, options=options)

            # 设置浏览器参数
            driver.implicitly_wait(10)
            driver.set_page_load_timeout(30)
            driver.set_script_timeout(30)

            # 设置窗口大小
            if 'headless' not in self.browser:
                driver.maximize_window()

            print(f"✅ 成功启动: {self.browser_config['name']}")
            return driver

        except Exception as e:
            print(f"❌ 浏览器启动失败: {e}")
            raise

    def get_browser_info(self):
        """获取浏览器信息"""
        return {
            'name': self.browser_config['name'],
            'type': self.browser,
            'is_headless': 'headless' in self.browser,
            'supports_javascript': True,
            'supports_cookies': True
        }

    @classmethod
    def get_available_browsers(cls):
        """获取可用的浏览器列表"""
        return list(cls.BROWSERS.keys())