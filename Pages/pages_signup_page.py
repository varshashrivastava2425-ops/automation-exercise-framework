"""SignUp Page Object Model"""
from pages.base_page import BasePage


class SignupPage(BasePage):
    """Page object for signup/registration page"""

    # Locators
    SIGNUP_NAME_INPUT = "input[data-qa='signup-name']"
    SIGNUP_EMAIL_INPUT = "input[data-qa='signup-email']"
    SIGNUP_BUTTON = "button[data-qa='signup-button']"
    ACCOUNT_FORM_TITLE = "h2:has-text('Enter Account Information')"

    def goto_signup(self):
        """Navigate to signup page"""
        self.goto("/login")

    def enter_name(self, name: str):
        """Enter name in signup form"""
        self.fill(self.SIGNUP_NAME_INPUT, name)

    def enter_email(self, email: str):
        """Enter email in signup form"""
        self.fill(self.SIGNUP_EMAIL_INPUT, email)

    def click_signup(self):
        """Click signup button"""
        self.click(self.SIGNUP_BUTTON)

    def signup(self, name: str, email: str):
        """Complete signup process"""
        self.goto_signup()
        self.enter_name(name)
        self.enter_email(email)
        self.click_signup()

    def is_account_form_visible(self) -> bool:
        """Check if account information form is visible"""
        return self.is_visible(self.ACCOUNT_FORM_TITLE)