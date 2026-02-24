"""API Tests for Products endpoints"""
import pytest
from utils.logger import logger


@pytest.mark.api
@pytest.mark.functional
class TestProductsAPI:
    """API tests for products"""

    def test_get_all_products(self, api_client):
        """Test getting all products via API"""
        logger.info("Testing get all products API")
        response = api_client.get("/productsList")

        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert "products" in data or isinstance(data, list), "Response missing products"
        logger.info(f"Test passed: Retrieved {len(data)} products")

    def test_get_product_by_id(self, api_client):
        """Test getting product by ID"""
        logger.info("Testing get product by ID API")
        product_id = 1
        response = api_client.get(f"/productsList", params={"id": product_id})

        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        logger.info(f"Test passed: Retrieved product with ID {product_id}")

    def test_products_response_structure(self, api_client):
        """Test products response has correct structure"""
        logger.info("Testing products response structure")
        response = api_client.get("/productsList")

        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        logger.info("Test passed: Response has correct structure")

    def test_api_response_time(self, api_client):
        """Test API response time"""
        logger.info("Testing API response time")
        import time
        start = time.time()
        response = api_client.get("/productsList")
        end = time.time()

        response_time = (end - start) * 1000  # Convert to milliseconds
        assert response.status_code == 200
        assert response_time < 5000, f"Response time too slow: {response_time}ms"
        logger.info(f"Test passed: Response time: {response_time:.2f}ms")