from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ShoppingCartPage:
    """购物车页面对象"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    CART_ITEMS = (By.CLASS_NAME, "cart-item")
    QUANTITY_INPUT = (By.CLASS_NAME, "quantity-input")
    REMOVE_BUTTON = (By.CLASS_NAME, "remove-btn")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    EMPTY_CART_MESSAGE = (By.CLASS_NAME, "empty-cart")
    ITEM_NAME = (By.CLASS_NAME, "item-name")
    ITEM_PRICE = (By.CLASS_NAME, "item-price")
    CART_TOTAL = (By.ID, "cart-total")
    ADD_TO_CART_BUTTON = (By.CLASS_NAME, "add-to-cart")

    def add_item_to_cart(self, item_id):
        add_button = (By.ID, f"add-{item_id}")
        self.wait.until(EC.element_to_be_clickable(add_button)).click()

    def remove_item(self, item_name):
        items = self.driver.find_elements(*self.CART_ITEMS)
        for item in items:
            name_element = item.find_element(*self.ITEM_NAME)
            if name_element.text == item_name:
                remove_btn = item.find_element(*self.REMOVE_BUTTON)
                remove_btn.click()
                break

    def update_quantity(self, item_name, new_quantity):
        items = self.driver.find_elements(*self.CART_ITEMS)
        for item in items:
            name_element = item.find_element(*self.ITEM_NAME)
            if name_element.text == item_name:
                quantity_input = item.find_element(*self.QUANTITY_INPUT)
                quantity_input.clear()
                quantity_input.send_keys(str(new_quantity))
                break

    def get_cart_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_cart_total(self):
        total_element = self.wait.until(EC.visibility_of_element_located(self.CART_TOTAL))
        return float(total_element.text.replace('$', ''))

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()

    def is_empty(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.EMPTY_CART_MESSAGE))
            return True
        except:
            return False

    def get_item_names(self):
        items = self.driver.find_elements(*self.CART_ITEMS)
        return [item.find_element(*self.ITEM_NAME).text for item in items]


class TestShoppingCart:
    """购物车功能测试"""

    def test_add_item_to_cart(self, driver):
        cart_page = ShoppingCartPage(driver)
        initial_count = cart_page.get_cart_items_count()
        cart_page.add_item_to_cart("item-123")
        new_count = cart_page.get_cart_items_count()
        assert new_count == initial_count + 1

    def test_remove_item_from_cart(self, driver):
        cart_page = ShoppingCartPage(driver)
        cart_page.add_item_to_cart("item-123")
        initial_count = cart_page.get_cart_items_count()
        cart_page.remove_item("Test Item")
        new_count = cart_page.get_cart_items_count()
        assert new_count == initial_count - 1

    def test_update_quantity(self, driver):
        cart_page = ShoppingCartPage(driver)
        cart_page.add_item_to_cart("item-123")
        cart_page.update_quantity("Test Item", 3)
        items = cart_page.get_item_names()
        assert "Test Item" in items

    def test_cart_total_calculation(self, driver):
        cart_page = ShoppingCartPage(driver)
        cart_page.add_item_to_cart("item-123")
        cart_page.add_item_to_cart("item-456")
        total = cart_page.get_cart_total()
        assert total > 0

    def test_empty_cart(self, driver):
        cart_page = ShoppingCartPage(driver)
        items = cart_page.get_cart_items_count()
        for i in range(items):
            cart_page.remove_item(cart_page.get_item_names()[0])
        assert cart_page.is_empty()

    def test_checkout_flow(self, driver):
        cart_page = ShoppingCartPage(driver)
        cart_page.add_item_to_cart("item-123")
        cart_page.checkout()
        assert "checkout" in driver.current_url