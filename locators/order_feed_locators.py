from selenium.webdriver.common.by import By

class OrderFeedLocators:
    LAST_ORDER = (By.CSS_SELECTOR, ".OrderFeed_list__OLh59 > li:first-child > a")
    ORDERS_ALL_TIME_COUNTER = (By.CSS_SELECTOR, ".undefined .OrderFeed_number__2MbrQ")
    ORDERS_TODAY_COUNTER = (By.CSS_SELECTOR, "div:last-child > p.OrderFeed_number__2MbrQ")
    IN_PROGRESS_COLUMN = (By.CSS_SELECTOR, ".OrderFeed_orderListReady__1YFem")
    IN_PROGRESS_ORDER_NUMBER = (By.CSS_SELECTOR, ".OrderFeed_orderListReady__1YFem .text.text_type_digits-default.mb-2")
    ORDER_DETAILS_MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened__']")