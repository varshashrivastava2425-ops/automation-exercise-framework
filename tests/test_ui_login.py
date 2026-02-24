"""UI Tests for Login functionality"""
import pytest
from pages.login_page import LoginPage
from utils.data_loader import DataLoader
from utils.logger import logger


@pytest.mark.ui
@pytest.mark.smoke
class TestLogin:
    """Login test cases"""

    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Setup before each test"""
        self.login_page = LoginPage(page)
        logger.info("Setup completed for LoginPage")

    def test_login_with_valid_credentials(self, page):
        """Test login with valid credentials"""
        logger.info("Testing login with valid credentials")
        self.login_page.login("testuser1@example.com", "Password@123")
        assert self.login_page.is_logged_in(), "User should be logged in"
        logger.info("Test passed: User logged in successfully")

    def test_login_with_invalid_email(self, page):
        """Test login with invalid email"""
        logger.info("Testing login with invalid email")
        self.login_page.goto_login()
        self.login_page.enter_email("invalid_email")
        self.login_page.enter_password("Password@123")
        self.login_page.click_login()
        assert self.login_page.is_error_displayed(), "Error message should be displayed"
        logger.info("Test passed: Error message displayed for invalid email")

    def test_login_with_empty_email(self, page):
        """Test login with empty email"""
        logger.info("Testing login with empty email")
        self.login_page.goto_login()
        self.login_page.enter_password("Password@123")
        self.login_page.click_login()
        assert self.login_page.is_error_displayed(), "Error message should be displayed"
        logger.info("Test passed: Error message displayed for empty email")

    def test_login_with_empty_password(self, page):
        """Test login with empty password"""
        logger.info("Testing login with empty password")
        self.login_page.goto_login()
        self.login_page.enter_email("testuser1@example.com")
        self.login_page.click_login()
        assert self.login_page.is_error_displayed(), "Error message should be displayed"
        logger.info("Test passed: Error message displayed for empty password")

    @pytest.mark.parametrize("email,password", [
        ("testuser1@example.com", "Password@123"),
        ("testuser2@example.com", "Password@123"),
        ("testuser3@example.com", "Password@123"),
    ])
    def test_login_with_multiple_users(self, page, email, password):
        """Test login with multiple user credentials (data-driven)"""
        logger.info(f"Testing login for user: {email}")
        self.login_page.login(email, password)
        assert self.login_page.is_logged_in(), f"User {email} should be logged in"
        logger.info(f"Test passed: User {email} logged in successfully")