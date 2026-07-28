import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from selenium.common.exceptions import TimeoutException

class OrderFeedPage(BasePage):
    @allure.step("Клик по первому заказу в ленте")
    def click_on_first_order(self):
        self.click_to_element(OrderFeedLocators.LAST_ORDER)

    @allure.step("Получение счетчика 'Выполнено за все время'")
    def get_all_time_counter(self):
        return self.get_text_from_element(OrderFeedLocators.ORDERS_ALL_TIME_COUNTER)

    @allure.step("Получение счетчика 'Выполнено за сегодня'")
    def get_today_counter(self):
        return self.get_text_from_element(OrderFeedLocators.ORDERS_TODAY_COUNTER)

    @allure.step("Получение номера заказа в разделе 'В работе'")
    def get_order_number_in_progress(self):
        return self.get_text_from_element(OrderFeedLocators.IN_PROGRESS_ORDER_NUMBER)

    @allure.step("Проверка отображения страницы 'Лента заказов'")
    def is_order_feed_page_displayed(self):
        try:
            self.wait_for_visibility_element(OrderFeedLocators.ORDERS_ALL_TIME_COUNTER)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка отображения деталей заказа")
    def is_order_details_modal_displayed(self):
        try:
            self.wait_for_visibility_element(OrderFeedLocators.ORDER_DETAILS_MODAL)
            return True
        except TimeoutException:
            return False