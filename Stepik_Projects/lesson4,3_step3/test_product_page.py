from selenium import webdriver
from pages.product_page import ProductPage


link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=newYear2019"


def test_guest_can_add_product_to_basket():
    browser = webdriver.Chrome()
    page = ProductPage(browser, link)

    try:
        page.open()

        product_name = page.get_product_name()
        product_price = page.get_product_price()

        page.add_product_to_basket()
        page.solve_quiz_and_get_code()

        page.should_be_product_added_to_basket(product_name)
        page.should_be_basket_price_same_as_product_price(product_price)
    finally:
        browser.quit()
