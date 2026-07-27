import pytest
import requests
import random
import string
from selenium import webdriver

class WebdriverFactory:
    @staticmethod
    def get_webdriver(browser_name):
        if browser_name == "firefox":
            return webdriver.Firefox()
        elif browser_name == "chrome":
            return webdriver.Chrome()

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    driver_instance = WebdriverFactory.get_webdriver(request.param)
    driver_instance.maximize_window()
    yield driver_instance
    driver_instance.quit()

@pytest.fixture
def create_test_user():
    def generate_random_string(length):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

    email = f"test_{generate_random_string(8)}@yandex.ru"
    password = generate_random_string(10)
    name = f"User_{generate_random_string(5)}"
    
    payload = {
        "email": email,
        "password": password,
        "name": name
    }
    
    response = requests.post('https://qa-stellarburgers.education-services.ru/api/auth/register', json=payload)
    access_token = response.json().get('accessToken')
    
    user_data = {
        "email": email,
        "password": password,
        "name": name,
        "token": access_token
    }
    
    yield user_data
    
    if access_token:
        headers = {'Authorization': access_token}
        requests.delete('https://qa-stellarburgers.education-services.ru/api/auth/user', headers=headers)