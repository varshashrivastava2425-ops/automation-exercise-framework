"""UI Tests for Products functionality"""
import pytest
from pages.products_page import ProductsPage
from utils.logger import logger


@pytest.mark.ui
@pytest.mark.functional
class TestProducts:
    """Product page test cases"""

    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Setup before each test"""
        self.products_page = ProductsPage(page)
        logger.info("Setup completed for ProductsPage")

    def test_products_page_loads(self, page):
        """Test products page loads successfully"""
        logger.info("Testing products page loads")
        self.products_page.goto_products()
        assert "products" in page.url.lower(), "URL should contain 'products'"
        logger.info("Test passed: Products page loaded successfully")

    def test_products_are_displayed(self, page):
        """Test products are displayed on page"""
        logger.info("Testing if products are displayed")
        self.products_page.goto_products()
        count = self.products_page.get_product_count()
        assert count > 0, "No products found on page"
        logger.info(f"Test passed: {count} products displayed")

    def test_add_product_to_cart(self, page):
        """Test adding product to cart"""
        logger.info("Testing adding product to cart")
        self.products_page.goto_products()
        initial_count = self.products_page.get_product_count()
        assert initial_count > 0, "No products to add"

        self.products_page.add_to_cart_by_index(0)
        logger.info("Test passed: Product added to cart")

    def test_get_product_details(self, page):
        """Test retrieving product title and price"""
        logger.info("Testing product details retrieval")
        self.products_page.goto_products()

        title = self.products_page.get_product_title(0)
        price = self.products_page.get_product_price(0)

        assert title, "Product title is empty"
        assert price, "Product price is empty"
        logger.info(f"Test passed: Product title: {title}, Price: {price}")

    def test_view_cart(self, page):
        """Test viewing cart"""
        logger.info("Testing view cart functionality")
        self.products_page.goto_products()
        self.products_page.add_to_cart_by_index(0)
        self.products_page.view_cart()

        assert "cart" in page.url.lower(), "URL should contain 'cart'"
        logger.info("Test passed: Cart viewed successfully")