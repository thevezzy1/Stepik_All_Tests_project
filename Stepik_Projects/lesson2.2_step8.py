import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

link = "http://suninjuly.github.io/file_input.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    text_inputs = browser.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='email']")
    values = ["Ivan", "Petrov", "test@example.com"]

    for element, value in zip(text_inputs, values):
        element.send_keys(value)

    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, "file.txt")

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("")

    browser.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(file_path)
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

finally:
    time.sleep(30)
    browser.quit()
    