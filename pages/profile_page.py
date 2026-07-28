import allure
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators
from selenium.common.exceptions import TimeoutException

class ProfilePage(BasePage):
    @allure.step("Переход в раздел 'История заказов'")
    def click_order_history(self):
        self.click_to_element(ProfilePageLocators.ORDER_HISTORY_BUTTON)

    @allure.step("Клик по кнопке 'Выход'")
    def click_logout_button(self):
        self.click_to_element(ProfilePageLocators.EXIT_BUTTON)
        
    @allure.step("Получение ID последнего заказа в истории")
    def get_last_order_id_in_history(self):
        return self.get_text_from_element(ProfilePageLocators.ORDER_CARD_IN_HISTORY)

    @allure.step("Проверка отображения страницы профиля")
    def is_profile_page_displayed(self):
        try:
            self.wait_for_visibility_element(ProfilePageLocators.EXIT_BUTTON)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка отображения истории заказов")
    def is_order_history_displayed(self):
        try:
            self.wait_for_presence_of_element(ProfilePageLocators.ORDER_HISTORY_CONTAINER)
            return True
        except TimeoutException:
            return False