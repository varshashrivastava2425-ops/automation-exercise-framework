"""Products Page Object Model"""
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """Page object for products/shop page"""

    # Locators
    PRODUCT_ITEMS = "div.productinfo"
    ADD_TO_CART_BUTTON = "a[data-product-id='{}']"
    PRODUCT_TITLE = "p"
    PRODUCT_PRICE = "h2"
    CONTINUE_BUTTON = "button:has-text('Continue Shopping')"
    VIEW_CART_BUTTON = "a:has-text('View Cart')"

    def goto_products(self):
        """Navigate to products page"""
        self.goto("/products")

    def get_product_count(self) -> int:
        """Get number of products displayed"""
        return len(self.page.query_selector_all(self.PRODUCT_ITEMS))

    def add_to_cart_by_index(self, index: int):
        """Add product to cart by index"""
        products = self.page.query_selector_all(self.PRODUCT_ITEMS)
        if index < len(products):
            add_btn = products[index].query_selector("a[data-product-id]")
            if add_btn:
                add_btn.click()

    def get_product_title(self, index: int) -> str:
        """Get product title by index"""
        products = self.page.query_selector_all(self.PRODUCT_ITEMS)
        if index < len(products):
            return products[index].query_selector(self.PRODUCT_TITLE).text_content()
        return ""

    def get_product_price(self, index: int) -> str:
        """Get product price by index"""
        products = self.page.query_selector_all(self.PRODUCT_ITEMS)
        if index < len(products):
            return products[index].query_selector(self.PRODUCT_PRICE).text_content()
        return ""

    def continue_shopping(self):
        """Click continue shopping button"""
        self.click(self.CONTINUE_BUTTON)

    def view_cart(self):
        """Click view cart button"""
        self.click(self.VIEW_CART_BUTTON)