import pytest
import allure


@allure.epic("简单功能验证")
class TestSimple:

    @allure.story("基础功能")
    @allure.title("测试框架基本功能")
    def test_basic_functionality(self):
        """测试框架基本功能"""
        assert 1 + 1 == 2

    @allure.story("环境配置")
    @allure.title("验证环境配置加载")
    def test_environment_config(self):
        """测试环境配置"""
        from config.environments import EnvironmentConfig
        config = EnvironmentConfig('test')
        assert config.base_url is not None
        assert config.timeout > 0

    @allure.story("浏览器配置")
    @allure.title("验证浏览器配置")
    def test_browser_config(self):
        """测试浏览器配置"""
        from config.browsers import BrowserConfig
        config = BrowserConfig('chrome')
        assert config.get_browser_info()['name'] == 'Google Chrome'