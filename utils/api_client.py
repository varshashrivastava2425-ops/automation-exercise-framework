"""API Client for making HTTP requests"""
import requests
from typing import Dict, Optional, Any
from utils.logger import logger


class APIClient:
    """API client for REST API testing"""

    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        logger.info(f"APIClient initialized with base URL: {base_url}")

    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """Make GET request"""
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET request to: {url}")
        response = self.session.get(url, params=params)
        logger.info(f"Response status: {response.status_code}")
        return response

    def post(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None) -> requests.Response:
        """Make POST request"""
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST request to: {url}")
        response = self.session.post(url, data=data, json=json)
        logger.info(f"Response status: {response.status_code}")
        return response

    def put(self, endpoint: str, data: Optional[Dict] = None, json: Optional[Dict] = None) -> requests.Response:
        """Make PUT request"""
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT request to: {url}")
        response = self.session.put(url, data=data, json=json)
        logger.info(f"Response status: {response.status_code}")
        return response

    def delete(self, endpoint: str) -> requests.Response:
        """Make DELETE request"""
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE request to: {url}")
        response = self.session.delete(url)
        logger.info(f"Response status: {response.status_code}")
        return response

    def close(self):
        """Close the session"""
        logger.info("Closing API session")
        self.session.close()