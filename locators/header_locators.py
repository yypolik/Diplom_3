from selenium.webdriver.common.by import By

class HeaderLocators:
    CONSTRUCTOR_BUTTON = (By.CSS_SELECTOR, "a[href='/'] p")
    ORDERS_FEED_BUTTON = (By.CSS_SELECTOR, "a[href='/feed'] p")
    PROFILE_BUTTON = (By.CSS_SELECTOR, "nav > .AppHeader_header__link__3D_hX p")       