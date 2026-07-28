import allure
from pages.base_page import BasePage
from locators.pwd_recovery_locators import PwdRecoveryLocators
from selenium.common.exceptions import TimeoutException

class PwdRecoveryPage(BasePage):
    @allure.step("Ввод email для восстановления пароля")
    def fill_email(self, email):
        self.set_text_to_element(PwdRecoveryLocators.RECOVERY_PWD_EMAIL_FIELD, email)

    @allure.step("Клик по кнопке 'Восстановить'")
    def click_recover_button(self):
        self.click_to_element(PwdRecoveryLocators.RECOVERY_BUTTON)
        

    @allure.step("Клик по иконке показа/скрытия пароля")
    def click_show_password_icon(self):
        self.click_to_element(PwdRecoveryLocators.SHOW_HIDE_PWD_BUTTON)

    @allure.step("Проверка активности поля ввода пароля")
    def check_password_field_is_active(self):
        try:
            self.wait_for_visibility_element(PwdRecoveryLocators.RECOVERY_PWD_FIELD_ACTIVE)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка отображения страницы 'Восстановление пароля'")
    def is_recovery_page_displayed(self):
        try:
            self.wait_for_visibility_element(PwdRecoveryLocators.RECOVERY_BUTTON)
            return True
        except TimeoutException:
            return False

    @allure.step("Проверка отображения страницы 'Сброс пароля'")
    def is_reset_password_page_displayed(self):
        try:
            self.wait_for_visibility_element(PwdRecoveryLocators.SHOW_HIDE_PWD_BUTTON)
            return True
        except TimeoutException:
            return False