"""Pages module for page objects"""
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.signup_page import SignupPage

__all__ = [
    'BasePage',
    'LoginPage',
    'ProductsPage',
    'SignupPage'
]