import allure
from pages.base_page import BasePage
from locators.header_locators import HeaderLocators

class HeaderPage(BasePage):
    @allure.step("Клик по кнопке 'Личный кабинет'")
    def click_profile_button(self):
        self.click_to_element(HeaderLocators.PROFILE_BUTTON)

    @allure.step("Клик по кнопке 'Конструктор'")
    def click_constructor_button(self):
        self.click_to_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке 'Лента заказов'")
    def click_orders_feed_button(self):
        self.click_to_element(HeaderLocators.ORDERS_FEED_BUTTON)