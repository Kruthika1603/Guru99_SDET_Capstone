
import pytest
from selenium import webdriver
from utilities.config import BASE_URL, BROWSER


@pytest.fixture
def driver():

    if BROWSER.lower() == "chrome":
        browser = webdriver.Chrome()

    elif BROWSER.lower() == "edge":
        browser = webdriver.Edge()

    else:
        raise ValueError("Unsupported browser")

    browser.maximize_window()
    browser.get(BASE_URL)

    yield browser

    browser.quit()
