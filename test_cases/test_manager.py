
from utilities.config import MANAGER_PAGE_TITLE
from utilities.utility import Utility
from pages.login_page import LoginPage
from pages.manager_page import ManagerPage


# Reusable login method
def login_to_application(driver):
    login = LoginPage(driver)
    user_id, password = Utility.read_login_data()

    login.enter_user_id(user_id)
    login.enter_password(password)
    login.click_login()


# TC04: Verify Manager Home Page Title
def test_manager_page_title(driver):
    login_to_application(driver)

    assert driver.title == MANAGER_PAGE_TITLE


# TC05: Verify Manager Page Links
def test_manager_page_links(driver):
    login_to_application(driver)

    manager = ManagerPage(driver)

    assert manager.is_manager_link_displayed()
    assert manager.is_new_customer_link_displayed()
