import math
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


LOGIN = "maksbelenkov1234@gmail.com"
PASSWORD = "Mm.03072007"

LINKS = [
    "https://stepik.org/lesson/236895/step/1",
    "https://stepik.org/lesson/236896/step/1",
    "https://stepik.org/lesson/236897/step/1",
    "https://stepik.org/lesson/236898/step/1",
    "https://stepik.org/lesson/236899/step/1",
    "https://stepik.org/lesson/236903/step/1",
    "https://stepik.org/lesson/236904/step/1",
    "https://stepik.org/lesson/236905/step/1",
]


def login_stepik(browser):
    wait = WebDriverWait(browser, 20)

    browser.get("https://stepik.org/learn?auth=login")

    email_input = wait.until(
        EC.element_to_be_clickable((By.ID, "id_login_email"))
    )
    email_input.clear()
    email_input.send_keys(LOGIN)

    password_input = browser.find_element(By.ID, "id_login_password")
    password_input.clear()
    password_input.send_keys(PASSWORD)

    browser.find_element(By.CSS_SELECTOR, "button.sign-form__btn").click()

    wait.until(
        EC.invisibility_of_element_located((By.ID, "id_login_email"))
    )


def solve_step(browser, link):
    wait = WebDriverWait(browser, 20)

    browser.get(link)

    try:
        again_btn = WebDriverWait(browser, 3).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.again-btn"))
        )
        browser.execute_script("arguments[0].scrollIntoView(true);", again_btn)
        again_btn.click()
        time.sleep(1)
    except TimeoutException:
        pass

    textarea = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea"))
    )
    textarea.clear()

    answer = str(math.log(int(time.time())))
    textarea.send_keys(answer)

    submit_btn = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.submit-submission"))
    )
    browser.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    submit_btn.click()

    feedback = WebDriverWait(browser, 25).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".smart-hints__hint"))
    ).text.strip()

    return feedback


def main():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)

    message_parts = []

    try:
        login_stepik(browser)

        for link in LINKS:
            try:
                feedback = solve_step(browser, link)
                print(f"{link} -> {feedback}")

                if feedback != "Correct!":
                    message_parts.append(feedback)

                time.sleep(2)

            except Exception as e:
                print(f"{link} -> ОШИБКА: {e}")

        print("\nКусочки текста:")
        for part in message_parts:
            print(part)

        print("\nИтоговая фраза:")
        print(" ".join(message_parts))

        input("\nНажми Enter для закрытия браузера...")

    finally:
        browser.quit()


if __name__ == "__main__":
    main()
