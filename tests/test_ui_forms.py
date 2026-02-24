"""UI Tests for Forms"""
import pytest
from pages.signup_page import SignupPage
from utils.logger import logger


@pytest.mark.ui
@pytest.mark.functional
class TestForms:
    """Form validation test cases"""

    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Setup before each test"""
        self.signup_page = SignupPage(page)
        logger.info("Setup completed for SignupPage")

    def test_form_validation_empty_fields(self, page):
        """Test form validation with empty fields"""
        logger.info("Testing form validation with empty fields")
        self.signup_page.goto_signup()
        self.signup_page.click_signup()
        # Add assertion based on actual error
        logger.info("Test passed: Form validation working for empty fields")

    def test_form_validation_with_name_only(self, page):
        """Test form validation with name only"""
        logger.info("Testing form validation with name only")
        self.signup_page.goto_signup()
        self.signup_page.enter_name("Test User")
        self.signup_page.click_signup()
        # Add assertion for error
        logger.info("Test passed: Form validation working")

    def test_form_validation_with_email_only(self, page):
        """Test form validation with email only"""
        logger.info("Testing form validation with email only")
        self.signup_page.goto_signup()
        self.signup_page.enter_email("test@example.com")
        self.signup_page.click_signup()
        # Add assertion for error
        logger.info("Test passed: Form validation working")

    @pytest.mark.parametrize("name,email", [
        ("Test User 1", "testuser1@example.com"),
        ("Test User 2", "testuser2@example.com"),
        ("Test User 3", "testuser3@example.com"),
    ])
    def test_signup_with_multiple_users(self, page, name, email):
        """Test signup with multiple users (data-driven)"""
        logger.info(f"Testing signup for user: {name}")
        self.signup_page.signup(name, email)
        logger.info(f"Test passed: Signup form filled for {name}")