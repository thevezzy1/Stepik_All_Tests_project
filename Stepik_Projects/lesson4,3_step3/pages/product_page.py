from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_basket(self):
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(ProductPageLocators.ADD_TO_BASKET_BUTTON)
        )
        button.click()

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def should_be_product_added_to_basket(self, product_name):
        success_name = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME)
        ).text

        assert product_name == success_name, (
            f"Название товара в сообщении не совпадает. "
            f"Ожидалось: {product_name}, получено: {success_name}"
        )

    def should_be_basket_price_same_as_product_price(self, product_price):
        basket_price = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(ProductPageLocators.BASKET_MESSAGE_PRICE)
        ).text

        assert product_price == basket_price, (
            f"Цена корзины не совпадает с ценой товара. "
            f"Ожидалось: {product_price}, получено: {basket_price}"
        )
        