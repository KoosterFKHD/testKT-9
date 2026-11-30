import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

pytestmark = [pytest.mark.ui]


@allure.feature("Login")
class TestLogin:

    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.story("Успешный вход")
    def test_valid_login(self, driver, base_url):
        driver.get(f"{base_url}/login")
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        #assert "/secure" in driver.current_url
        WebDriverWait(driver, 10).until(EC.url_contains("/secure"))
        assert "You logged into a secure area!" in driver.page_source

    @pytest.mark.regression
    @pytest.mark.negative
    @allure.story("Неверный пароль")
    def test_invalid_password(self, driver, base_url):
        driver.get(f"{base_url}/login")
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("wrong_password")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        err = driver.find_element(By.ID, "flash").text
        assert "Your password is invalid!" in err

    @pytest.mark.regression
    @pytest.mark.negative
    @pytest.mark.parametrize("user,pwd,expected", [
        ("", "SuperSecretPassword!", "Your username is invalid!"),
        ("tomsmith", "", "Your password is invalid!"),
    ])
    @allure.story("Валидация полей")
    def test_login_validation(self, driver, base_url, user, pwd, expected):
        driver.get(f"{base_url}/login")
        if user:
            driver.find_element(By.ID, "username").send_keys(user)
        if pwd:
            driver.find_element(By.ID, "password").send_keys(pwd)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        err = driver.find_element(By.ID, "flash").text
        assert expected in err