from selenium.webdriver.common.by import By

class ConstructorPageLocators:
    INGREDIENT = (By.CSS_SELECTOR, "ul[class*='ingredients__list']:first-of-type > a:first-of-type")
    INGREDIENT_MODAL = (By.CSS_SELECTOR, ".Modal_modal__contentBox__sCy8X")
    INGREDIENT_MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, ".Modal_modal_opened__3ISw4 .Modal_modal__close_modified__3V5XS")
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, "ul[class*='ingredients__list']:first-of-type > a:first-of-type .counter_counter__num__3nue1")
    PLACE_ORDER_BUTTON = (By.CSS_SELECTOR, ".button_button__33qZ0")
    CONSTRUCTOR_BASKET = (By.CSS_SELECTOR, ".constructor-element_pos_top span")
    TEXT_START_COOK = (By.CSS_SELECTOR, ".text_type_main-small.mb-2")
    ORDER_SUCCESS_MODAL = (By.CSS_SELECTOR, "div[class*='Modal_modal__'] p[class*='text_type_main-medium']")