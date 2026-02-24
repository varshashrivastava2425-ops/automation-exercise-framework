"""E2E Tests for Checkout flow"""
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from utils.logger import logger


@pytest.mark.e2e
class TestCheckoutFlow:
    """End-to-end checkout test cases"""

    def test_complete_purchase_flow(self, page):
        """Test complete purchase flow: Login -> Browse -> Add to Cart -> View Cart"""
        logger.info("Starting E2E test: Complete purchase flow")

        # Step 1: Login
        logger.info("Step 1: User login")
        login_page = LoginPage(page)
        login_page.login("testuser1@example.com", "Password@123")
        assert login_page.is_logged_in(), "User should be logged in"
        logger.info("Step 1 passed: User logged in")

        # Step 2: Browse products
        logger.info("Step 2: Browse products")
        products_page = ProductsPage(page)
        products_page.goto_products()
        assert products_page.get_product_count() > 0, "Products should be displayed"
        logger.info("Step 2 passed: Products displayed")

        # Step 3: Get product details
        logger.info("Step 3: Get product details")
        title = products_page.get_product_title(0)
        price = products_page.get_product_price(0)
        assert title and price, "Product details should be available"
        logger.info(f"Step 3 passed: Product - {title}, Price: {price}")

        # Step 4: Add to cart
        logger.info("Step 4: Add product to cart")
        products_page.add_to_cart_by_index(0)
        logger.info("Step 4 passed: Product added to cart")

        # Step 5: View cart
        logger.info("Step 5: View cart")
        products_page.view_cart()
        cart_page = CartPage(page)
        assert "cart" in page.url.lower(), "Should be on cart page"
        assert cart_page.get_cart_items_count() > 0, "Cart should have items"
        logger.info("Step 5 passed: Cart viewed successfully")

        logger.info("E2E test passed: Complete purchase flow successful")

    def test_multiple_products_purchase(self, page):
        """Test adding multiple products to cart"""
        logger.info("Starting E2E test: Multiple products purchase")

        # Login
        login_page = LoginPage(page)
        login_page.login("testuser1@example.com", "Password@123")

        # Browse and add multiple products
        products_page = ProductsPage(page)
        products_page.goto_products()
        product_count = products_page.get_product_count()

        assert product_count >= 2, "Should have at least 2 products"

        # Add first product
        products_page.add_to_cart_by_index(0)
        products_page.continue_shopping()

        # Add second product
        products_page.add_to_cart_by_index(1)
        products_page.view_cart()

        # Verify cart
        cart_page = CartPage(page)
        assert cart_page.get_cart_items_count() >= 2, "Cart should have at least 2 items"
        logger.info("E2E test passed: Multiple products added to cart")