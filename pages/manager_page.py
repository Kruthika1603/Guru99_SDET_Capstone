
from selenium.webdriver.common.by import By


class ManagerPage:

    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver

    def is_manager_link_displayed(self):
        return self.driver.find_element(*self.MANAGER_LINK).is_displayed()

    def is_new_customer_link_displayed(self):
        return self.driver.find_element(*self.NEW_CUSTOMER_LINK).is_displayed()
