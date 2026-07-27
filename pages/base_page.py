from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def wait_for_visibility_element(self, locator):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))

    def wait_for_invisibility_element(self, locator):
        WebDriverWait(self.driver, 10).until(expected_conditions.invisibility_of_element_located(locator))

    def wait_for_clickable_element(self, locator):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(locator))

    def click_to_element(self, locator):
        self.wait_for_clickable_element(locator)
        self.scroll_to_element(locator)
        try:
            self.find_element(locator).click()
        except:
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true}));", element)

    def set_text_to_element(self, locator, text):
        self.wait_for_visibility_element(locator)
        self.find_element(locator).send_keys(text)

    def get_text_from_element(self, locator):
        self.wait_for_visibility_element(locator)
        return self.find_element(locator).text

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def open_page(self, url):
        self.driver.get(url)

    def wait_for_exact_url(self, expected_url):
        WebDriverWait(self.driver, 10).until(expected_conditions.url_to_be(expected_url))

    def wait_for_presence_of_element(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.presence_of_element_located(locator))

    def drag_and_drop_element(self, source_locator, target_locator):
        self.wait_for_clickable_element(source_locator)
        
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        
        self.scroll_to_element(source_locator)

        js_script = """
            function createEvent(type) {
                var event = document.createEvent("CustomEvent");
                event.initCustomEvent(type, true, true, null);
                event.dataTransfer = {
                    data: {},
                    setData: function(type, val) { this.data[type] = val; },
                    getData: function(type) { return this.data[type]; }
                };
                return event;
            }

            function dispatchEvent(elem, type, event) {
                if (elem.dispatchEvent) {
                    elem.dispatchEvent(event);
                } else if (elem.fireEvent) {
                    elem.fireEvent("on" + type, event);
                }
            }

            function simulateHTML5DragAndDrop(source, target) {
                var dragStartEvent = createEvent('dragstart');
                dispatchEvent(source, 'dragstart', dragStartEvent);
                
                var dragOverEvent = createEvent('dragover');
                dispatchEvent(target, 'dragover', dragOverEvent);
                
                var dropEvent = createEvent('drop');
                dropEvent.dataTransfer = dragStartEvent.dataTransfer;
                dispatchEvent(target, 'drop', dropEvent);
                
                var dragEndEvent = createEvent('dragend');
                dragEndEvent.dataTransfer = dragStartEvent.dataTransfer;
                dispatchEvent(source, 'dragend', dragEndEvent);
            }

            simulateHTML5DragAndDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(js_script, source, target)