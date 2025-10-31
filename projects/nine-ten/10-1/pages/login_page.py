from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "loginBtn")
    ERROR_MESSAGE = (By.ID, "errorMessage")
    SUCCESS_MESSAGE = (By.ID, "successMessage")

    def navigate_to_login(self):
        from config.test_config import TestConfig
        self.driver.get(TestConfig.BASE_URL)
        return self

    def enter_username(self, username):
        user_input = self.wait.until(
            EC.presence_of_element_located(self.USERNAME_INPUT)
        )
        user_input.clear()
        user_input.send_keys(username)
        return self

    def enter_password(self, password):
        pass_input = self.wait.until(
            EC.presence_of_element_located(self.PASSWORD_INPUT)
        )
        pass_input.clear()
        pass_input.send_keys(password)
        return self

    def click_login(self):
        login_btn = self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        )
        login_btn.click()
        return self

    def get_error_message(self):
        try:
            error = self.wait.until(
                EC.visibility_of_element_located(self.ERROR_MESSAGE)
            )
            return error.text
        except:
            return None

    def get_success_message(self):
        try:
            success = self.wait.until(
                EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
            )
            return success.text
        except:
            return None

    def login(self, username, password):
        return (self.enter_username(username)
                .enter_password(password)
                .click_login())