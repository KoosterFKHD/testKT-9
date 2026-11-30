import allure
import pytest
from selenium.webdriver.common.by import By

pytestmark = [pytest.mark.ui]


@allure.feature("Add/Remove Elements")
class TestAddRemove:

    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.story("Добавление одной кнопки")
    def test_add_one_element(self, driver, base_url):
        driver.get(f"{base_url}/add_remove_elements/")
        driver.find_element(By.CSS_SELECTOR, "button[onclick='addElement()']").click()
        buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(buttons) == 1

    @pytest.mark.positive
    @allure.story("Добавление нескольких кнопок")
    def test_add_multiple_elements(self, driver, base_url):
        driver.get(f"{base_url}/add_remove_elements/")
        add_btn = driver.find_element(By.CSS_SELECTOR, "button[onclick='addElement()']")
        for _ in range(3):
            add_btn.click()
        buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(buttons) == 3

    @pytest.mark.positive
    @allure.story("Удаление всех кнопок")
    def test_remove_elements(self, driver, base_url):
        driver.get(f"{base_url}/add_remove_elements/")
        add_btn = driver.find_element(By.CSS_SELECTOR, "button[onclick='addElement()']")
        for _ in range(3):
            add_btn.click()
        for btn in driver.find_elements(By.CLASS_NAME, "added-manually"):
            btn.click()
        buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(buttons) == 0

    @pytest.mark.negative
    @allure.story("Удаление без предварительного добавления")
    def test_remove_without_add(self, driver, base_url):
        driver.get(f"{base_url}/add_remove_elements/")
        buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(buttons) == 0