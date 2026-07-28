import allure
import urls
from pages.login_page import LoginPage
from pages.header_page import HeaderPage
from pages.profile_page import ProfilePage

class TestProfile:
    @allure.title("Переход по клику на 'Личный кабинет'")
    def test_go_to_profile_page(self, driver, create_test_user):
        login_page = LoginPage(driver)
        header_page = HeaderPage(driver)
        profile_page = ProfilePage(driver)
    
        login_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        login_page.wait_for_exact_url(urls.BASE_URL)
        header_page.click_profile_button()
    
        assert profile_page.is_profile_page_displayed()

    @allure.title("Переход в раздел 'История заказов'")
    def test_go_to_order_history(self, driver, create_test_user):
        login_page = LoginPage(driver)
        header_page = HeaderPage(driver)
        profile_page = ProfilePage(driver)
        
        login_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        login_page.wait_for_exact_url(urls.BASE_URL)
        header_page.click_profile_button()
        profile_page.click_order_history()
        
        assert profile_page.is_order_history_displayed()

    @allure.title("Выход из аккаунта")
    def test_logout_from_profile(self, driver, create_test_user):
        login_page = LoginPage(driver)
        header_page = HeaderPage(driver)
        profile_page = ProfilePage(driver)
        
        login_page.open_page(urls.LOGIN_URL)
        login_page.fill_login_data_and_submit(create_test_user["email"], create_test_user["password"])
        login_page.wait_for_exact_url(urls.BASE_URL)
        header_page.click_profile_button()
        profile_page.click_logout_button()
        
        assert login_page.is_login_page_displayed()