"""Base Page Object Model class for all page objects"""
from playwright.sync_api import Page, expect


class BasePage:
    """Base class for all page objects"""

    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://automationexercise.com"

    def goto(self, path: str = ""):
        """Navigate to a URL"""
        url = f"{self.base_url}{path}"
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")

    def click(self, selector: str):
        """Click an element"""
        self.page.click(selector)

    def fill(self, selector: str, text: str):
        """Fill text in an input field"""
        self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        """Get text from an element"""
        return self.page.text_content(selector)

    def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return self.page.is_visible(selector)

    def wait_for_element(self, selector: str, timeout: int = 5000):
        """Wait for element to be visible"""
        self.page.wait_for_selector(selector, timeout=timeout)

    def take_screenshot(self, name: str):
        """Take a screenshot"""
        self.page.screenshot(path=f"screenshots/{name}.png")

    def get_url(self) -> str:
        """Get current URL"""
        return self.page.url

    def refresh(self):
        """Refresh the page"""
        self.page.reload()

    def go_back(self):
        """Go back to previous page"""
        self.page.go_back()

    def switch_to_new_tab(self):
        """Switch to newly opened tab"""
        with self.page.context.expect_page() as new_page:
            yield new_page.value