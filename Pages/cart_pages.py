"""Cart Page Object Model"""
from pages.base_page import BasePage
from utils.logger import logger


class CartPage(BasePage):
    """Page object for shopping cart page"""

    # Locators
    CART_ITEMS = "table tbody tr"
    REMOVE_BUTTON = "a[data-product-id='{}']"
    PROCEED_CHECKOUT = "a:has-text('Proceed To Checkout')"
    QUANTITY_INPUT = "input[name='quantity']"
    PRICE_COLUMN = "td:nth-child(3)"
    TOTAL_PRICE = "div:has-text('Total')"
    EMPTY_CART_MESSAGE = ".alert-warning"

    def goto_cart(self):
        """Navigate to cart page"""
        logger.info("Navigating to cart page")
        self.goto("/view_cart")

    def get_cart_items_count(self) -> int:
        """Get number of items in cart"""
        count = len(self.page.query_selector_all(self.CART_ITEMS))
        logger.info(f"Cart items count: {count}")
        return count

    def remove_item_from_cart(self, index: int):
        """Remove item from cart by index"""
        logger.info(f"Removing item at index {index} from cart")
        items = self.page.query_selector_all(self.CART_ITEMS)
        if index < len(items):
            remove_btn = items[index].query_selector("a")
            if remove_btn:
                remove_btn.click()

    def update_quantity(self, index: int, quantity: int):
        """Update quantity of item in cart"""
        logger.info(f"Updating quantity for item {index} to {quantity}")
        items = self.page.query_selector_all(self.CART_ITEMS)
        if index < len(items):
            qty_input = items[index].query_selector(self.QUANTITY_INPUT)
            if qty_input:
                qty_input.fill(str(quantity))

    def proceed_to_checkout(self):
        """Click proceed to checkout button"""
        logger.info("Clicking proceed to checkout button")
        self.click(self.PROCEED_CHECKOUT)

    def is_cart_empty(self) -> bool:
        """Check if cart is empty"""
        is_empty = self.get_cart_items_count() == 0
        logger.info(f"Cart empty: {is_empty}")
        return is_empty