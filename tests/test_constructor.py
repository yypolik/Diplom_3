import allure
import urls
from pages.header_page import HeaderPage
from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage

class TestConstructor:
    @allure.title("Переход по клику на 'Конструктор'")
    def test_go_to_constructor(self, driver):
        header_page = HeaderPage(driver)
        constructor_page = ConstructorPage(driver)
        
        header_page.open_page(urls.LOGIN_URL)
        header_page.click_constructor_button()
        
        assert constructor_page.is_constructor_page_displayed()

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_go_to_order_feed(self, driver):
        header_page = HeaderPage(driver)
        order_feed_page = OrderFeedPage(driver)
        
        header_page.open_page(urls.BASE_URL)
        header_page.click_orders_feed_button()
        
        assert order_feed_page.is_order_feed_page_displayed()

    @allure.title("Появление всплывающего окна с деталями при клике на ингредиент")
    def test_open_ingredient_modal(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(urls.BASE_URL)
        constructor_page.click_first_ingredient()
        
        assert constructor_page.is_ingredient_modal_displayed()

    @allure.title("Закрытие всплывающего окна кликом по крестику")
    def test_close_ingredient_modal(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(urls.BASE_URL)
        constructor_page.click_first_ingredient()
        constructor_page.close_ingredient_modal()
        
        assert constructor_page.is_ingredient_modal_closed() 

    @allure.title("Увеличение каунтера при добавлении ингредиента в заказ")
    def test_ingredient_counter_increases(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.open_page(urls.BASE_URL)
        
        initial_count = constructor_page.get_ingredient_counter()
        constructor_page.add_ingredient_to_basket()
        
        new_count = constructor_page.get_ingredient_counter()
        assert new_count > initial_count

    @allure.title("Оформление заказа залогиненным пользователем")
    def test_place_order_by_logged_user(self, driver, create_test_user):
        login_page = LoginPage(driver)
        constructor_page = ConstructorPage(driver)
        
        login_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        constructor_page.add_ingredient_to_basket()
        constructor_page.click_place_order()
        
        assert constructor_page.is_order_success_modal_displayed()