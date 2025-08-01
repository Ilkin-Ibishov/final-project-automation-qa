from data.constants import *
from data.locators import *
from playwright.sync_api import expect
import time


class ProductsPage:
    def __init__(self, page):
        self.page = page
        self.url = CONSTANTS_PRODUCTS_URL
        self.title_locator = page.locator(LOCATORS_ALL_PRODUCTS_HEADER)
        self.search_input_locator = page.locator(LOCATORS_SEARCH_INPUT)
        self.search_button_locator = page.locator(LOCATORS_SEARCH_BUTTON)
        self.product_items_locator = page.locator(LOCATORS_PRODUCT_ITEMS)
        self.add_to_cart_button_locator = page.locator(LOCATORS_ADD_TO_CART_BUTTON)
        self.continue_shopping_button_locator = page.locator(LOCATORS_CONTINUE_SHOPPING_BUTTON)
        self.view_cart_button_locator = page.locator(LOCATORS_VIEW_CART_BUTTON)
        
    def goto(self):
        """Navigate to products page with wait"""
        self.page.goto(self.url, wait_until="networkidle")
        self.wait_for_page_load()

    def wait_for_page_load(self):
        """Wait for products page to be fully loaded"""
        expect(self.title_locator).to_be_visible()
        expect(self.product_items_locator.first).to_be_visible()

    def verify_products_page_loaded(self):
        """Verify products page is properly loaded"""
        expect(self.page).to_have_url(CONSTANTS_PRODUCTS_URL)
        expect(self.title_locator).to_have_text(CONSTANTS_PRODUCTS_PAGE_TITLE)
        expect(self.product_items_locator.first).to_be_visible()

    def search_product(self, search_term):
        """Search for products with wait"""
        expect(self.search_input_locator).to_be_visible()
        self.search_input_locator.fill(search_term)
        self.search_button_locator.click()
        self.page.wait_for_load_state("networkidle")
        
        # Wait for search results to update
        time.sleep(1)

    def get_products_count(self):
        """Get number of products displayed"""
        self.page.wait_for_timeout(1000)  # Wait for products to load
        return self.product_items_locator.count()

    def get_product_names(self):
        """Get list of all product names"""
        product_name_elements = self.page.locator(LOCATORS_PRODUCT_NAME).all()
        return [element.text_content() for element in product_name_elements]

    def add_first_product_to_cart(self):
        """Add first product to cart with proper wait"""
        first_product = self.product_items_locator.first
        expect(first_product).to_be_visible()
        
        # Hover to show add to cart button
        first_product.hover()
        
        # Wait for add to cart button to be visible
        add_to_cart_btn = first_product.locator(LOCATORS_ADD_TO_CART_BUTTON)
        expect(add_to_cart_btn).to_be_visible()
        add_to_cart_btn.click()
        
        # Wait for modal to appear
        self.wait_for_cart_modal()

    def add_product_to_cart_by_index(self, index):
        """Add product to cart by index"""
        product = self.product_items_locator.nth(index)
        expect(product).to_be_visible()
        
        product.hover()
        add_to_cart_btn = product.locator(LOCATORS_ADD_TO_CART_BUTTON)
        expect(add_to_cart_btn).to_be_visible()
        add_to_cart_btn.click()
        
        self.wait_for_cart_modal()

    def wait_for_cart_modal(self):
        """Wait for cart modal to appear"""
        cart_modal = self.page.locator(LOCATORS_CART_MODAL)
        expect(cart_modal).to_be_visible()

    def continue_shopping(self):
        """Click continue shopping button with wait"""
        self.wait_for_cart_modal()
        expect(self.continue_shopping_button_locator).to_be_visible()
        self.continue_shopping_button_locator.click()
        
        # Wait for modal to disappear
        cart_modal = self.page.locator(LOCATORS_CART_MODAL)
        expect(cart_modal).not_to_be_visible()

    def view_cart_from_modal(self):
        """Click view cart from modal with wait"""
        self.wait_for_cart_modal()
        expect(self.view_cart_button_locator).to_be_visible()
        self.view_cart_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def verify_search_results_displayed(self, search_term):
        """Verify search results are displayed correctly"""
        search_header = self.page.locator(LOCATORS_SEARCH_RESULTS_HEADER)
        expect(search_header).to_have_text(CONSTANTS_SEARCHED_PRODUCTS_TITLE)
        
        # Verify at least one product is displayed
        assert self.get_products_count() > 0, f"No search results found for '{search_term}'"

    def verify_no_search_results(self):
        """Verify no search results are displayed"""
        expect(self.page.locator(LOCATORS_NO_SEARCH_RESULTS)).to_be_visible()

    def click_search_button(self):
        """Click search button (magnifying glass icon)"""
        expect(self.search_button_locator).to_be_visible()
        self.search_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def verify_searched_products_header(self):
        """Verify 'SEARCHED PRODUCTS' header is visible"""
        expect(self.page.locator(LOCATORS_SEARCHED_PRODUCTS_HEADER)).to_be_visible()
        expect(self.page.locator(LOCATORS_SEARCHED_PRODUCTS_HEADER)).to_have_text(CONSTANTS_SEARCHED_PRODUCTS_TITLE)

    def get_search_results(self):
        """Get search results as list of product objects"""
        products = []
        product_elements = self.product_items_locator.all()
        
        for element in product_elements:
            try:
                name = element.locator(LOCATORS_PRODUCT_NAME).text_content()
                price = element.locator(LOCATORS_PRODUCT_PRICE).text_content()
                products.append({
                    "name": name,
                    "price": price,
                    "element": element
                })
            except:
                continue
        
        return products

    def click_first_search_result(self):
        """Click on first search result to verify product details"""
        first_product = self.product_items_locator.first
        expect(first_product).to_be_visible()
        
        # Click View Product button
        view_product_btn = first_product.locator(LOCATORS_VIEW_PRODUCT_BUTTON)
        expect(view_product_btn).to_be_visible()
        view_product_btn.click()
        self.page.wait_for_load_state("networkidle")

    def verify_product_detail_page_loaded(self):
        """Verify that product detail page opens with correct information"""
        expect(self.page.locator(LOCATORS_PRODUCT_DETAIL_NAME)).to_be_visible()

    def get_product_detail_name(self):
        """Get product detail name"""
        return self.page.locator(LOCATORS_PRODUCT_DETAIL_NAME).text_content()

    def get_product_detail_price(self):
        """Get product detail price"""
        return self.page.locator(LOCATORS_PRODUCT_DETAIL_PRICE).text_content()

    def navigate_back_to_products(self):
        """Navigate back to products page"""
        self.page.go_back()
        self.wait_for_page_load()

    def enter_search_term(self, search_term):
        """Enter search term in search input"""
        expect(self.search_input_locator).to_be_visible()
        self.search_input_locator.fill(search_term)

    def get_all_products(self):
        """Get all products as list of dictionaries"""
        products = []
        product_elements = self.product_items_locator.all()
        for element in product_elements:
            try:
                name = element.locator(LOCATORS_PRODUCT_NAME).text_content()
                price = element.locator(LOCATORS_PRODUCT_PRICE).text_content()
                products.append({"name": name, "price": price, "element": element})
            except:
                continue
        return products

    def click_view_product(self, product_element):
        """Click view product button for a specific product element"""
        view_product_btn = product_element.locator(LOCATORS_VIEW_PRODUCT_BUTTON)
        expect(view_product_btn).to_be_visible()
        view_product_btn.click()
        self.page.wait_for_load_state("networkidle")

    def hover_over_product(self, product_element):
        """Hover over a specific product element"""
        product_element.hover()

    def add_product_to_cart(self, product_element):
        """Add a specific product to cart"""
        add_to_cart_btn = product_element.locator(LOCATORS_ADD_TO_CART_BUTTON)
        expect(add_to_cart_btn).to_be_visible()
        add_to_cart_btn.click()
        self.wait_for_cart_modal() 