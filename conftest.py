import pytest
import os
import sys
from datetime import datetime
from pathlib import Path

# Get the root directory
ROOT_DIR = Path(__file__).parent
sys.path.insert(0, str(ROOT_DIR))

from playwright.sync_api import sync_playwright

# Import constants first (before logger)
try:
    from utils.constants import (
        BROWSER, HEADLESS, SCREENSHOT_DIR, VIDEO_DIR, HAR_DIR,
        VIEWPORT_WIDTH, VIEWPORT_HEIGHT
    )
except ImportError as e:
    print(f"Error importing constants: {e}")
    BROWSER = "chromium"
    HEADLESS = False
    SCREENSHOT_DIR = "screenshots"
    VIDEO_DIR = "videos"
    HAR_DIR = "har"
    VIEWPORT_WIDTH = 1920
    VIEWPORT_HEIGHT = 1080

# Import logger
try:
    from utils.logger import logger
except ImportError as e:
    print(f"Error importing logger: {e}")
    import logging

    logger = logging.getLogger(__name__)

# Create necessary directories
for directory in [SCREENSHOT_DIR, VIDEO_DIR, HAR_DIR]:
    os.makedirs(directory, exist_ok=True)


def pytest_addoption(parser):
    """Add custom command-line options"""
    parser.addoption(
        "--headless",
        action="store_true",
        default=HEADLESS,
        help="Run tests in headless mode"
    )


@pytest.fixture(scope="session")
def browser_name(pytestconfig):
    """Get browser name from command-line option"""
    return pytestconfig.getoption("browser", default=BROWSER)


@pytest.fixture(scope="session")
def headless_mode(pytestconfig):
    """Get headless mode from command-line option"""
    return pytestconfig.getoption("headless", default=HEADLESS)


@pytest.fixture(scope="function")
def page(playwright, browser_name, headless_mode):
    """Create a new page for each test with recording enabled"""

    logger.info(f"Starting test with browser: {browser_name}")

    # Get the browser
    if browser_name == "chromium":
        browser = playwright.chromium.launch(headless=headless_mode)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=headless_mode)
    elif browser_name == "webkit":
        browser = playwright.webkit.launch(headless=headless_mode)
    else:
        browser = playwright.chromium.launch(headless=headless_mode)

    # Create context with video and HAR recording
    context = browser.new_context(
        record_video_dir=VIDEO_DIR,
        record_har_path=os.path.join(HAR_DIR, "test.har")
    )

    page = context.new_page()
    page.set_viewport_size({"width": VIEWPORT_WIDTH, "height": VIEWPORT_HEIGHT})

    yield page

    # Cleanup
    context.close()
    browser.close()
    logger.info("Test completed")


@pytest.fixture(scope="function")
def api_client():
    """Fixture for API client"""
    from utils.api_client import APIClient
    from utils.constants import API_BASE_URL
    return APIClient(base_url=API_BASE_URL)


def pytest_runtest_makereport(item, call):
    """Capture screenshots on test failure"""
    if call.excinfo is not None and hasattr(item, "funcargs"):
        if "page" in item.funcargs:
            page = item.funcargs["page"]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = os.path.join(SCREENSHOT_DIR, f"{item.name}_{timestamp}.png")
            page.screenshot(path=screenshot_path)
            logger.error(f"Test failed: {item.name}. Screenshot: {screenshot_path}")