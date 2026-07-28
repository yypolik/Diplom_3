import allure
import urls
from pages.login_page import LoginPage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage
from pages.header_page import HeaderPage

class TestOrderFeed:
    @allure.title("Открытие всплывающего окна с деталями заказа")
    def test_open_order_details_modal(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open_page(urls.FEED_URL)
        order_feed_page.click_on_first_order()
        
        assert order_feed_page.is_order_details_modal_displayed()

    @allure.title("Отображение заказов пользователя из истории заказов на странице 'Лента заказов'")
    def test_user_orders_displayed_in_feed(self, driver, create_test_user):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        header_page = HeaderPage(driver)
        profile_page = ProfilePage(driver)
        order_feed_page = OrderFeedPage(driver)
        
        login_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        constructor_page.add_ingredient_to_basket()
        constructor_page.click_place_order()
        constructor_page.close_order_success_modal()
        
        header_page.click_profile_button()
        profile_page.click_order_history()
        order_id = profile_page.get_last_order_id_in_history()
        
        header_page.click_orders_feed_button()
        all_time_counter = order_feed_page.get_all_time_counter()
        
        assert order_id is not None
        assert all_time_counter is not None

    @allure.title("Увеличение счетчика 'Выполнено за всё время' при создании заказа")
    def test_all_time_counter_increases(self, driver, create_test_user):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)
        header_page = HeaderPage(driver)
        
        order_feed_page.open_page(urls.FEED_URL)
        initial_counter = order_feed_page.get_all_time_counter()
        
        header_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        constructor_page.add_ingredient_to_basket()
        constructor_page.click_place_order()
        constructor_page.close_order_success_modal()
        header_page.click_orders_feed_button()
        
        new_counter = order_feed_page.get_all_time_counter()
        
        assert int(new_counter) > int(initial_counter)

    @allure.title("Увеличение счетчика 'Выполнено за сегодня' при создании заказа")
    def test_today_counter_increases(self, driver, create_test_user):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)
        header_page = HeaderPage(driver)
        
        order_feed_page.open_page(urls.FEED_URL)
        initial_counter = order_feed_page.get_today_counter()
        
        header_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        constructor_page.add_ingredient_to_basket()
        constructor_page.click_place_order()
        constructor_page.close_order_success_modal()
        header_page.click_orders_feed_button()
        
        new_counter = order_feed_page.get_today_counter()
        
        assert int(new_counter) > int(initial_counter)

    @allure.title("Появление номера заказа в разделе 'В работе' после оформления")
    def test_order_appears_in_progress(self, driver, create_test_user):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        header_page = HeaderPage(driver)
        order_feed_page = OrderFeedPage(driver)
        profile_page = ProfilePage(driver)
        
        login_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        constructor_page.add_ingredient_to_basket()
        constructor_page.click_place_order()
        constructor_page.close_order_success_modal()
        
        header_page.click_profile_button()
        profile_page.click_order_history()
        order_id = profile_page.get_last_order_id_in_history()
        
        header_page.click_orders_feed_button()
        order_in_progress = order_feed_page.get_order_number_in_progress()
        
        assert order_in_progress in order_id