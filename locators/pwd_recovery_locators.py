from selenium.webdriver.common.by import By

class PwdRecoveryLocators:
    RECOVERY_PWD_EMAIL_FIELD = (By.CSS_SELECTOR, ".text.input__textfield[type='text']")
    RECOVERY_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    SHOW_HIDE_PWD_BUTTON = (By.CSS_SELECTOR, ".input__icon > svg")
    RECOVERY_PWD_FIELD = (By.CSS_SELECTOR, ".input_type_password")
    RECOVERY_PWD_FIELD_ACTIVE = (By.CSS_SELECTOR, ".input_status_active") 
    RECOVERY_PWD_TEXT = (By.XPATH, "//h2[text()='Восстановление пароля']")



