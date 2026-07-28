import allure
from pages.base_page import BasePage
from locators.constructor_page_locators import ConstructorPageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException

class ConstructorPage(BasePage):
    @allure.step("Клик по ингредиенту")
    def click_first_ingredient(self):
        self.click_to_element(ConstructorPageLocators.INGREDIENT)

    @allure.step("Закрытие модального окна ингредиента")
    def close_ingredient_modal(self):
        self.click_to_element(ConstructorPageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)

    @allure.step("Проверка видимости модального окна ингредиента")
    def is_ingredient_modal_displayed(self):
        try:
            self.wait_for_visibility_element(ConstructorPageLocators.INGREDIENT_MODAL)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка закрытия модального окна ингредиента")
    def is_ingredient_modal_closed(self):
        try:
            self.wait_for_invisibility_element(ConstructorPageLocators.INGREDIENT_MODAL)
            return True
        except TimeoutException:
            return False

    @allure.step("Добавление ингредиента в корзину")
    def add_ingredient_to_basket(self):
        self.drag_and_drop_element(
            ConstructorPageLocators.INGREDIENT, 
            ConstructorPageLocators.CONSTRUCTOR_BASKET
        )

    @allure.step("Получение значения счетчика ингредиента")
    def get_ingredient_counter(self):
        self.wait_for_visibility_element(ConstructorPageLocators.INGREDIENT_COUNTER)
        return self.get_text_from_element(ConstructorPageLocators.INGREDIENT_COUNTER)

    @allure.step("Клик по кнопке 'Оформить заказ'")
    def click_place_order(self):
        self.click_to_element(ConstructorPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Закрытие модального окна успешного заказа")
    def close_order_success_modal(self):
        self.click_to_element(ConstructorPageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)

    @allure.step("Проверка отображения конструктора бургеров")
    def is_constructor_page_displayed(self):
        try:
            self.wait_for_visibility_element(ConstructorPageLocators.CONSTRUCTOR_BASKET)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка видимости модального окна успешного заказа")
    def is_order_success_modal_displayed(self):
        try:
            self.wait_for_visibility_element(ConstructorPageLocators.ORDER_SUCCESS_MODAL)
            return True
        except TimeoutException:
            return False

    @allure.step("Ожидаем изменения счетчика ингредиента")
    def wait_for_counter_to_increase(self, initial_count):
        WebDriverWait(self.driver, 5).until(lambda d: int(self.get_ingredient_counter()) > int(initial_count))