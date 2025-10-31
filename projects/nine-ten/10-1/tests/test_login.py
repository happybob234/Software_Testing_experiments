import pytest
import allure
from pages.login_page import LoginPage
from utils.test_utils import setup_driver
from config.test_config import TestConfig


@allure.epic("用户认证模块")
@allure.feature("登录功能")
class TestLogin:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.config = TestConfig
        self.driver = setup_driver(self.config)
        self.login_page = LoginPage(self.driver)
        yield
        if self.driver:
            self.driver.quit()

    @allure.story("成功登录场景")
    @allure.title("管理员成功登录")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.login
    def test_successful_login_admin(self):
        with allure.step("导航到登录页面"):
            self.login_page.navigate_to_login()

        with allure.step("输入管理员账号密码"):
            self.login_page.login("admin", "admin123")

        with allure.step("验证登录成功消息"):
            success_message = self.login_page.get_success_message()
            allure.attach(f"实际成功消息: {success_message}", name="成功消息")
            assert success_message is not None
            assert "管理员登录成功" in success_message

    @allure.story("成功登录场景")
    @allure.title("普通用户成功登录")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    @pytest.mark.login
    def test_successful_login_user(self):
        with allure.step("导航到登录页面"):
            self.login_page.navigate_to_login()

        with allure.step("输入普通用户账号密码"):
            self.login_page.login("user", "user123")

        with allure.step("验证登录成功消息"):
            success_message = self.login_page.get_success_message()
            assert success_message is not None
            assert "用户登录成功" in success_message

    @allure.story("失败登录场景")
    @allure.title("使用错误凭证登录")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.login
    def test_login_with_invalid_credentials(self):
        with allure.step("导航到登录页面"):
            self.login_page.navigate_to_login()

        with allure.step("输入错误的用户名和密码"):
            self.login_page.login("wrong_user", "wrong_pass")

        with allure.step("验证错误消息"):
            error_message = self.login_page.get_error_message()
            allure.attach(f"实际错误消息: {error_message}", name="错误消息")
            assert error_message is not None
            assert "用户名或密码错误" in error_message

    @allure.story("表单验证")
    @allure.title("空用户名登录验证")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_login_with_empty_username(self):
        self.login_page.navigate_to_login()
        self.login_page.login("", "password")
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "请输入用户名" in error_message

    @allure.story("表单验证")
    @allure.title("空密码登录验证")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_login_with_empty_password(self):
        self.login_page.navigate_to_login()
        self.login_page.login("username", "")
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "请输入密码" in error_message

    @allure.story("边界值测试")
    @allure.title("短用户名验证")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_short_username(self):
        self.login_page.navigate_to_login()
        self.login_page.login("ab", "password123")
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "用户名至少需要3个字符" in error_message

    @allure.story("边界值测试")
    @allure.title("短密码验证")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_short_password(self):
        self.login_page.navigate_to_login()
        self.login_page.login("username", "123")
        error_message = self.login_page.get_error_message()
        assert error_message is not None
        assert "密码至少需要6个字符" in error_message

    @allure.story("参数化测试")
    @allure.title("多种登录场景测试")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("username,password,expected_message,expected_success", [
        ("admin", "admin123", "管理员登录成功", True),
        ("user", "user123", "用户登录成功", True),
        ("wronguser", "wrongpass", "用户名或密码错误", False),  # 使用足够长的密码
        ("", "password", "请输入用户名", False),
        ("username", "", "请输入密码", False),
        ("ab", "password123", "用户名至少需要3个字符", False),  # 短用户名
        ("username", "123", "密码至少需要6个字符", False),  # 短密码
    ])
    def test_login_parameterized(self, username, password, expected_message, expected_success):
        with allure.step(f"测试数据: 用户名={username}, 密码={password}"):
            self.login_page.navigate_to_login()
            self.login_page.login(username, password)

            if expected_success:
                actual_message = self.login_page.get_success_message()
            else:
                actual_message = self.login_page.get_error_message()

            allure.attach(f"期望消息: {expected_message}", name="期望结果")
            allure.attach(f"实际消息: {actual_message}", name="实际结果")
            assert actual_message is not None
            assert expected_message in actual_message