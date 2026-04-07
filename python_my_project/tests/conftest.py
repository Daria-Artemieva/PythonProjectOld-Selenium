import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope='session')
def driver():
    options = Options()
    if os.getenv('HEADLESS', '1') == '1':
        options.add_argument('--headless=new')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')

    driver_instance = webdriver.Chrome(options=options)
    yield driver_instance
    driver_instance.quit()


@pytest.fixture()
def set_up():
    print('Test started')
    yield
    print('Test finished')


@pytest.fixture(scope='module')
def set_group():
    print('Enter system')
    yield
    print('Exit system')
