import allure
import pytest
from selenium.webdriver.common.by import By

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@allure.feature("Checkboxes")
class TestCheckboxes:

    @pytest.mark.positive
    @allure.story("Количество чекбоксов на странице")
    def test_checkboxes_count(self, driver, base_url):
        driver.get(f"{base_url}/checkboxes")
        boxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
        assert len(boxes) == 2

    @pytest.mark.positive
    @allure.story("Переключение первого чекбокса")
    def test_toggle_first_checkbox(self, driver, base_url):
        driver.get(f"{base_url}/checkboxes")
        boxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
        
        initial_state = boxes[0].is_selected()
        boxes[0].click()
        
        assert boxes[0].is_selected() != initial_state

    @pytest.mark.positive
    @allure.story("Переключение второго чекбокса")
    def test_toggle_second_checkbox(self, driver, base_url):
        driver.get(f"{base_url}/checkboxes")
        boxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
        
        initial_state = boxes[1].is_selected()
        boxes[1].click()
        
        assert boxes[1].is_selected() != initial_state