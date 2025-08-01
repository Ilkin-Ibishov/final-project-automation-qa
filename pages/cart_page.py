from data.constants import *
from data.locators import *
from playwright.sync_api import expect


class CartPage:
    def __init__(self, page):
        self.page = page
        self.url = CONSTANTS_CART_URL
        self.cart_items_locator = page.locator(LOCATORS_CART_ITEMS)
        self.cart_product_name_locator = page.locator(LOCATORS_CART_PRODUCT_NAME)
        self.cart_product_price_locator = page.locator(LOCATORS_CART_PRODUCT_PRICE)
        self.cart_product_quantity_locator = page.locator(LOCATORS_CART_PRODUCT_QUANTITY)
        self.cart_product_total_locator = page.locator(LOCATORS_CART_PRODUCT_TOTAL)
        self.proceed_checkout_button_locator = page.locator(LOCATORS_PROCEED_CHECKOUT_BUTTON)
        self.cart_info_table_locator = page.locator(LOCATORS_CART_INFO_TABLE)
        self.delete_product_button_locator = page.locator(LOCATORS_DELETE_PRODUCT_BUTTON)

    def goto(self):
        """Navigate to cart page with wait"""
        self.page.goto(self.url, wait_until="networkidle")
        self.wait_for_page_load()

    def wait_for_page_load(self):
        """Wait for cart page to be fully loaded"""
        expect(self.cart_info_table_locator).to_be_visible()

    def verify_cart_page_loaded(self):
        """Verify cart page is properly loaded"""
        expect(self.page).to_have_url(CONSTANTS_CART_URL)
        expect(self.cart_info_table_locator).to_be_visible()

    def get_cart_items_count(self):
        """Get number of items in cart"""
        self.page.wait_for_timeout(1000)  # Wait for cart to load
        return self.cart_items_locator.count()

    def get_cart_item_names(self):
        """Get list of all cart item names"""
        if self.get_cart_items_count() == 0:
            return []
        return self.cart_product_name_locator.all_text_contents()

    def get_cart_item_prices(self):
        """Get list of all cart item prices"""
        if self.get_cart_items_count() == 0:
            return []
        return self.cart_product_price_locator.all_text_contents()

    def get_cart_item_quantities(self):
        """Get list of all cart item quantities"""
        if self.get_cart_items_count() == 0:
            return []
        return self.cart_product_quantity_locator.all_text_contents()

    def get_cart_item_totals(self):
        """Get list of all cart item totals"""
        if self.get_cart_items_count() == 0:
            return []
        return self.cart_product_total_locator.all_text_contents()

    def get_cart_item_details(self, index=None):
        """Get details of cart item by index, or all items if index is None"""
        if index is not None:
            # Return single item
            if self.get_cart_items_count() <= index:
                return None
                
            item = self.cart_items_locator.nth(index)
            return {
                "name": item.locator(LOCATORS_CART_PRODUCT_NAME).text_content(),
                "price": item.locator(LOCATORS_CART_PRODUCT_PRICE).text_content(),
                "quantity": item.locator(LOCATORS_CART_PRODUCT_QUANTITY).text_content(),
                "total": item.locator(LOCATORS_CART_PRODUCT_TOTAL).text_content()
            }
        else:
            # Return all items as list
            return self.get_cart_items()

    def verify_cart_has_items(self):
        """Verify cart contains items"""
        assert self.get_cart_items_count() > 0, "Cart is empty"

    def verify_cart_is_empty(self):
        """Verify cart is empty"""
        assert self.get_cart_items_count() == 0, "Cart is not empty"

    def verify_product_in_cart(self, product_name):
        """Verify specific product is in cart"""
        cart_names = self.get_cart_item_names()
        product_found = any(product_name.lower() in name.lower() for name in cart_names)
        assert product_found, f"Product '{product_name}' not found in cart"

    def remove_product_from_cart(self, product_name_or_index=0):
        """Remove product from cart by index or product name"""
        initial_count = self.get_cart_items_count()
        
        if isinstance(product_name_or_index, str):
            # Remove by product name
            cart_items = self.get_cart_items()
            for i, item in enumerate(cart_items):
                if product_name_or_index.lower() in item["name"].lower():
                    delete_btn = self.cart_items_locator.nth(i).locator(LOCATORS_DELETE_PRODUCT_BUTTON)
                    expect(delete_btn).to_be_visible()
                    delete_btn.click()
                    break
            else:
                raise ValueError(f"Product '{product_name_or_index}' not found in cart")
        else:
            # Remove by index
            index = product_name_or_index
            if self.get_cart_items_count() <= index:
                raise ValueError(f"Cannot remove item at index {index}, cart has {self.get_cart_items_count()} items")
                
            delete_btn = self.cart_items_locator.nth(index).locator(LOCATORS_DELETE_PRODUCT_BUTTON)
            expect(delete_btn).to_be_visible()
            delete_btn.click()
        
        # Wait for item to be removed
        self.page.wait_for_function(
            f"document.querySelectorAll('{LOCATORS_CART_ITEMS}').length < {initial_count}"
        )

    def proceed_to_checkout(self):
        """Click proceed to checkout button"""
        expect(self.proceed_checkout_button_locator).to_be_visible()
        self.proceed_checkout_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def verify_checkout_button_visible(self):
        """Verify checkout button is visible"""
        expect(self.proceed_checkout_button_locator).to_be_visible()

    def calculate_expected_total(self):
        """Calculate expected total from individual item totals"""
        item_totals = self.get_cart_item_totals()
        total = 0
        for item_total in item_totals:
            # Remove currency symbol and convert to float
            price_str = item_total.replace("Rs. ", "").replace("$", "").replace(",", "")
            total += float(price_str)
        return total

    def get_cart_items(self):
        """Get all cart items as list of dictionaries"""
        items = []
        count = self.get_cart_items_count()
        
        for i in range(count):
            item = self.get_cart_item_details(i)
            if item:
                items.append(item)
        
        return items

    def get_total_price(self):
        """Get the total price displayed on cart page"""
        try:
            # Look for total price element
            total_element = self.page.locator(LOCATORS_CART_TOTAL_PRICE)
            if total_element.is_visible():
                return total_element.text_content()
            
            # If no specific total element, calculate from items
            return f"${self.calculate_expected_total():.2f}"
        except:
            return None

    def click_continue_shopping(self):
        """Click continue shopping button"""
        continue_shopping_btn = self.page.locator("a.btn-success")
        expect(continue_shopping_btn).to_be_visible()
        continue_shopping_btn.click()
        self.page.wait_for_load_state("networkidle") 