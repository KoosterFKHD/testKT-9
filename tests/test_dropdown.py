import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@allure.feature("Dropdown")
class TestDropdown:

    @pytest.mark.positive
    @allure.story("Выбор первой опции")
    def test_select_option_1(self, driver, base_url):
        driver.get(f"{base_url}/dropdown")
        Select(driver.find_element(By.ID, "dropdown")).select_by_value("1")
        selected = Select(driver.find_element(By.ID, "dropdown")) \
            .first_selected_option.text
        assert selected == "Option 1"

    @pytest.mark.positive
    @allure.story("Выбор второй опции")
    def test_select_option_2(self, driver, base_url):
        driver.get(f"{base_url}/dropdown")
        Select(driver.find_element(By.ID, "dropdown")).select_by_value("2")
        selected = Select(driver.find_element(By.ID, "dropdown")) \
            .first_selected_option.text
        assert selected == "Option 2"

    @pytest.mark.negative
    @allure.story("Попытка выбрать несуществующую опцию")
    def test_invalid_option(self, driver, base_url):
        driver.get(f"{base_url}/dropdown")
        with pytest.raises(Exception):
            Select(driver.find_element(By.ID, "dropdown")) \
                .select_by_value("999")