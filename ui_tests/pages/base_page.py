# base_page.py
# This module defines the BasePage class, which serves as the foundation for all
# page objects in the UI test suite. It wraps common Playwright interactions
# (navigation, visibility checks, text retrieval) so that individual page classes
# can inherit and reuse them without duplication.

from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page                              # Store the Playwright Page instance for use across all methods
        self.base_url = "https://www.saucedemo.com"  # Define the root URL shared by all pages

    def navigate(self, path: str = ""):
        # Build the full URL by appending the given path to the base URL, then navigate to it
        self.page.goto(f"{self.base_url}{path}")

    def is_element_visible(self, selector: str) -> bool:
        # Locate the element by CSS/XPath selector and return whether it is currently visible
        return self.page.locator(selector).is_visible()

    def get_element_text(self, selector: str) -> str:
        # Locate the element, retrieve its text content, and strip surrounding whitespace
        return self.page.locator(selector).text_content().strip()