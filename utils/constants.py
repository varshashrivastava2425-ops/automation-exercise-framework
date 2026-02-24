"""Constants and configuration for the framework"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base URLs
BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")
API_BASE_URL = os.getenv("API_BASE_URL", "https://automationexercise.com/api")

# Browser Configuration
BROWSER = os.getenv("BROWSER", "chromium")
HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
VIEWPORT_WIDTH = 1920
VIEWPORT_HEIGHT = 1080

# Timeout (milliseconds)
TIMEOUT = int(os.getenv("TIMEOUT", "30000"))
IMPLICIT_WAIT = 10000
EXPLICIT_WAIT = 15000

# Test Data
TEST_EMAIL = os.getenv("TEST_EMAIL", "testuser@example.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "Password@123")

# Directories
REPORT_DIR = os.getenv("REPORT_DIR", "reports")
SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "screenshots")
VIDEO_DIR = os.getenv("VIDEO_DIR", "videos")
HAR_DIR = os.getenv("HAR_DIR", "har")
LOG_DIR = os.getenv("LOG_DIR", "logs")
TEST_DATA_DIR = "test_data"

# Create directories
for directory in [REPORT_DIR, SCREENSHOT_DIR, VIDEO_DIR, HAR_DIR, LOG_DIR]:
    os.makedirs(directory, exist_ok=True)

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Application URLs
LOGIN_URL = f"{BASE_URL}/login"
PRODUCTS_URL = f"{BASE_URL}/products"
CART_URL = f"{BASE_URL}/view_cart"
CHECKOUT_URL = f"{BASE_URL}/checkout"

# API Endpoints
PRODUCTS_API = f"{API_BASE_URL}/productsList"
USER_API = f"{API_BASE_URL}/userAccount"