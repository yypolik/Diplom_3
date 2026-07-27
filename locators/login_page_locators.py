from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_FIELD = (By.CSS_SELECTOR, ".text.input__textfield[type='text']")
    PWD_FIELD = (By.CSS_SELECTOR, ".text.input__textfield[type='password']")
    RECOVER_PWD_BUTTON = (By.CSS_SELECTOR, "div > p:nth-child(2) > .Auth_link__1fOlj")
    LOGIN_BUTTON = (By.CSS_SELECTOR, ".button_button__33qZ0")