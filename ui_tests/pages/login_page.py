# login_page.py
# This module defines the LoginPage class, which represents the login screen of
# the SauceDemo application. It inherits from BasePage and provides methods to
# interact with the login form — entering credentials, submitting the form, and
# retrieving or checking error messages on failed login attempts.

from playwright.sync_api import Page
from ui_tests.pages.base_page import BasePage

class LoginPage(BasePage):
    # CSS selectors for all interactive elements on the login page
    USERNAME_INPUT = "#user-name"               # Username text field
    PASSWORD_INPUT = "#password"                # Password text field
    LOGIN_BUTTON = "#login-button"              # Submit button to trigger login
    ERROR_MESSAGE = "[data-test='error']"       # Error banner shown on failed login
    ERROR_CLOSE_BUTTON = "#error-button"        # Button to dismiss the error banner

    def __init__(self, page: Page):
        super().__init__(page)  # Initialize BasePage with the Playwright Page instance

    def navigate_to_login(self):
        # Navigate to the base URL (the login page is the root of the site)
        self.navigate()

    def enter_username(self, username: str):
        # Fill the username input field with the provided value
        self.page.fill(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        # Fill the password input field with the provided value
        self.page.fill(self.PASSWORD_INPUT, password)

    def click_login(self):
        # Click the login button to submit the form
        self.page.click(self.LOGIN_BUTTON)

    def login(self, username: str, password: str):
        # Perform a full login flow: enter credentials then click login
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self  # Return self to allow method chaining

    def get_error_message(self) -> str:
        # Retrieve and return the text of the error message banner
        return self.get_element_text(self.ERROR_MESSAGE)

    def is_error_display(self) -> bool:
        # Return True if the error message banner is currently visible
        return self.is_element_visible(self.ERROR_MESSAGE)

