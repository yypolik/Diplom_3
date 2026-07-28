import allure
import urls
import data
from pages.login_page import LoginPage
from pages.pwd_recovery_page import PwdRecoveryPage

class TestPwdRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_recovery_page(self, driver):
        login_page = LoginPage(driver)
        recovery_page = PwdRecoveryPage(driver)
        login_page.open_page(urls.LOGIN_URL)
        login_page.click_recover_password()
        
        assert recovery_page.is_recovery_page_displayed()

    @allure.title("Ввод почты и клик по кнопке 'Восстановить'")
    def test_input_email_and_submit(self, driver):
        recovery_page = PwdRecoveryPage(driver)
        recovery_page.open_page(urls.FORGOT_PASSWORD_URL)
        recovery_page.fill_email(data.VALID_EMAIL)
        recovery_page.click_recover_button()
        
        assert recovery_page.is_reset_password_page_displayed()

    @allure.title("Клик по кнопке показать/скрыть пароль подсвечивает поле")
    def test_show_password_button_makes_field_active(self, driver):
        recovery_page = PwdRecoveryPage(driver)
        recovery_page.open_page(urls.FORGOT_PASSWORD_URL)
        recovery_page.fill_email(data.VALID_EMAIL)
        recovery_page.click_recover_button()
        recovery_page.click_show_password_icon()
        
        assert recovery_page.check_password_field_is_active()