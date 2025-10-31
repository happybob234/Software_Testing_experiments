import logging
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def setup_driver(config):
    if config.BROWSER.lower() == "chrome":
        chrome_options = Options()
        if config.HEADLESS:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        raise ValueError(f"Unsupported browser: {config.BROWSER}")

    driver.implicitly_wait(config.TIMEOUT)
    driver.maximize_window()
    return driver


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("test_framework.log"),
            logging.StreamHandler()
        ]
    )


def take_screenshot(driver, name):
    """截图并附加到 Allure 报告"""
    try:
        screenshot = driver.get_screenshot_as_png()
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        logging.error(f"截图失败: {e}")