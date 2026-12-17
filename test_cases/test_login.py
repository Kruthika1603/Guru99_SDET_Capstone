
from utilities.config import LOGIN_PAGE_TITLE, MANAGER_PAGE_TITLE
from utilities.utility import Utility
from pages.login_page import LoginPage


# TC01: Verify Login Page Title
def test_login_page_title(driver):
    assert driver.title == LOGIN_PAGE_TITLE


# TC02: Verify Login Page UI Elements
def test_login_page_elements(driver):
    login = LoginPage(driver)

    assert login.is_user_id_displayed()
    assert login.is_password_displayed()
    assert login.is_login_button_displayed()
    assert login.is_reset_button_displayed()


# TC03: Verify Successful Login
def test_successful_login(driver):
    login = LoginPage(driver)

    user_id, password = Utility.read_login_data()

    login.enter_user_id(user_id)
    login.enter_password(password)
    login.click_login()

    assert driver.title == MANAGER_PAGE_TITLE
