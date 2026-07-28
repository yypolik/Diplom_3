import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from selenium.common.exceptions import TimeoutException

class LoginPage(BasePage):
    @allure.step("Клик по кнопке 'Восстановить пароль'")
    def click_recover_password(self):
        self.click_to_element(LoginPageLocators.RECOVER_PWD_BUTTON)

    @allure.step("Ввод данных для авторизации и клик 'Войти'")
    def fill_login_data_and_submit(self, email, password):
        self.set_text_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.set_text_to_element(LoginPageLocators.PWD_FIELD, password)
        self.click_to_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Проверка отображения страницы авторизации")
    def is_login_page_displayed(self):
        try:
            self.wait_for_visibility_element(LoginPageLocators.LOGIN_BUTTON)
            return True
        except TimeoutException:
            return False