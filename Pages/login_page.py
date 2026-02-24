"""Login Page Object Model"""
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for login page"""

    # Locators
    LOGIN_EMAIL_INPUT = "input[data-qa='login-email']"
    LOGIN_PASSWORD_INPUT = "input[data-qa='login-password']"
    LOGIN_BUTTON = "button[data-qa='login-button']"
    ERROR_MESSAGE = "p"  # Adjust based on actual element

    def goto_login(self):
        """Navigate to login page"""
        self.goto("/login")

    def enter_email(self, email: str):
        """Enter email in login form"""
        self.fill(self.LOGIN_EMAIL_INPUT, email)

    def enter_password(self, password: str):
        """Enter password in login form"""
        self.fill(self.LOGIN_PASSWORD_INPUT, password)

    def click_login(self):
        """Click login button"""
        self.click(self.LOGIN_BUTTON)

    def login(self, email: str, password: str):
        """Complete login process"""
        self.goto_login()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        """Get error message if login fails"""
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Check if error message is displayed"""
        return self.is_visible(self.ERROR_MESSAGE)