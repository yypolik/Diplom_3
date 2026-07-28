from selenium.webdriver.common.by import By

class ProfilePageLocators:
    ORDER_HISTORY_BUTTON  = (By.CSS_SELECTOR, "a[href='/account/order-history']")
    EXIT_BUTTON = (By.CSS_SELECTOR, ".Account_button__14Yp3")
    ORDER_CARD_IN_HISTORY = (By.CSS_SELECTOR, "li.mb-6:last-child")
    ORDER_HISTORY_LIST = (By.CSS_SELECTOR, ".OrderHistory_orderHistory__qy1VB")
    ORDER_HISTORY_CONTAINER = (By.CSS_SELECTOR, ".OrderHistory_orderHistory__qy1VB")