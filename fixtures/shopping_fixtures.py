"""
Shopping and Cart Fixtures

This module contains fixtures for managing shopping cart scenarios and product operations.
Provides pre-loaded carts, empty carts, and various shopping states for testing.
"""

import pytest


@pytest.fixture
def cart_with_products(navigate_to_products, cart_page):
    """
    Add multiple products to cart and return cart page.
    
    This fixture provides a cart pre-loaded with 2 products for testing
    cart operations, calculations, and checkout scenarios.
    
    Args:
        navigate_to_products: Products page from navigate_to_products fixture
        cart_page: Cart page object from cart_page fixture
        
    Returns:
        CartPage: Cart page object with products already added
    """
    # Add first product to cart
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.continue_shopping()
    
    # Add second product to cart
    navigate_to_products.add_product_to_cart_by_index(1)
    navigate_to_products.view_cart_from_modal()
    
    # Verify cart page is loaded with products
    cart_page.verify_cart_page_loaded()
    cart_page.verify_cart_has_items()
    
    return cart_page


@pytest.fixture
def empty_cart(navigate_to_cart):
    """
    Ensure cart is empty for testing empty cart scenarios.
    
    Args:
        navigate_to_cart: Cart page from navigate_to_cart fixture
        
    Returns:
        CartPage: Cart page object with verified empty state
    """
    # Navigate to cart and verify it's empty (or clear it)
    navigate_to_cart.verify_cart_page_loaded()
    
    # If cart has items, remove them to ensure empty state
    try:
        if navigate_to_cart.verify_cart_has_items():
            cart_items = navigate_to_cart.get_cart_item_details()
            for item in cart_items:
                navigate_to_cart.remove_product_from_cart(item["name"])
    except:
        pass  # Cart is already empty
    
    navigate_to_cart.verify_cart_is_empty()
    return navigate_to_cart


@pytest.fixture
def cart_with_single_product(navigate_to_products, cart_page):
    """
    Add a single product to cart for focused testing.
    
    Args:
        navigate_to_products: Products page from navigate_to_products fixture
        cart_page: Cart page object from cart_page fixture
        
    Returns:
        CartPage: Cart page object with single product added
    """
    # Add only first product to cart
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.view_cart_from_modal()
    
    # Verify cart page and single item
    cart_page.verify_cart_page_loaded()
    cart_page.verify_cart_has_items()
    
    cart_items = cart_page.get_cart_item_details()
    assert len(cart_items) == 1, f"Expected 1 item in cart, found {len(cart_items)}"
    
    return cart_page


@pytest.fixture
def cart_with_multiple_quantities(navigate_to_products, cart_page):
    """
    Add the same product multiple times to test quantity handling.
    
    Args:
        navigate_to_products: Products page from navigate_to_products fixture
        cart_page: Cart page object from cart_page fixture
        
    Returns:
        CartPage: Cart page object with quantity testing setup
    """
    # Add same product multiple times
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.continue_shopping()
    
    # Add same product again
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.view_cart_from_modal()
    
    # Verify cart page is loaded
    cart_page.verify_cart_page_loaded()
    cart_page.verify_cart_has_items()
    
    return cart_page


@pytest.fixture
def shopping_session(logged_in_user, navigate_to_products):
    """
    Provide a complete shopping session context with logged-in user.
    
    Args:
        logged_in_user: Logged-in user from logged_in_user fixture
        navigate_to_products: Products page from navigate_to_products fixture
        
    Returns:
        dict: Dictionary containing shopping session information
    """
    return {
        "user": logged_in_user["user_data"],
        "products_page": navigate_to_products,
        "session_type": "authenticated_shopping",
        "can_checkout": True,
        "has_payment_methods": True  # Simulate payment capability
    }


@pytest.fixture
def guest_shopping_session(navigate_to_products):
    """
    Provide a guest shopping session context (no login).
    
    Args:
        navigate_to_products: Products page from navigate_to_products fixture
        
    Returns:
        dict: Dictionary containing guest shopping session information
    """
    return {
        "user": None,
        "products_page": navigate_to_products,
        "session_type": "guest_shopping",
        "can_checkout": False,  # Guest users typically need to login/register
        "has_payment_methods": False
    }


@pytest.fixture
def product_search_results(navigate_to_products, search_terms):
    """
    Navigate to products page with search results loaded.
    
    Args:
        navigate_to_products: Products page from navigate_to_products fixture
        search_terms: Search terms from search_terms fixture
        
    Returns:
        ProductsPage: Products page with search results for 'dress'
    """
    # Perform search and verify results
    navigate_to_products.search_product(search_terms["dress"])
    navigate_to_products.verify_search_results_displayed(search_terms["dress"])
    
    return navigate_to_products


@pytest.fixture
def cart_calculation_helper():
    """
    Provide helper functions for cart calculations and validations.
    
    Returns:
        dict: Dictionary containing calculation helper functions
    """
    def calculate_item_total(price_text, quantity_text):
        """Calculate expected total for a cart item."""
        try:
            price = float(price_text.replace("Rs. ", "").replace(",", ""))
            quantity = int(quantity_text)
            return price * quantity
        except (ValueError, AttributeError):
            return 0.0
    
    def calculate_cart_subtotal(cart_items):
        """Calculate expected subtotal for all cart items."""
        subtotal = 0.0
        for item in cart_items:
            price = float(item.get("price", "0").replace("Rs. ", "").replace(",", ""))
            quantity = int(item.get("quantity", "1"))
            subtotal += price * quantity
        return subtotal
    
    def validate_price_format(price_text):
        """Validate that price is in expected format."""
        import re
        pattern = r'^Rs\. \d{1,3}(,\d{3})*$'
        return bool(re.match(pattern, price_text))
    
    def compare_prices(expected, actual, tolerance=0.01):
        """Compare two prices with tolerance for floating point precision."""
        try:
            exp_val = float(str(expected).replace("Rs. ", "").replace(",", ""))
            act_val = float(str(actual).replace("Rs. ", "").replace(",", ""))
            return abs(exp_val - act_val) <= tolerance
        except (ValueError, AttributeError):
            return False
    
    return {
        "calculate_item_total": calculate_item_total,
        "calculate_subtotal": calculate_cart_subtotal,
        "validate_price_format": validate_price_format,
        "compare_prices": compare_prices
    }


@pytest.fixture
def shopping_workflow_helper():
    """
    Provide helper functions for complete shopping workflows.
    
    Returns:
        dict: Dictionary containing workflow helper functions
    """
    def add_products_by_search(products_page, search_term, count=1):
        """Add products to cart by searching and selecting."""
        products_page.search_product(search_term)
        products_page.verify_search_results_displayed(search_term)
        
        for i in range(count):
            products_page.add_product_to_cart_by_index(i)
            if i < count - 1:  # Don't click continue on the last item
                products_page.continue_shopping()
        
        return products_page
    
    def complete_checkout_flow(cart_page, user_data):
        """Simulate complete checkout flow (up to payment)."""
        cart_page.verify_cart_has_items()
        cart_page.click_proceed_to_checkout()
        
        # This would typically involve:
        # - Address verification
        # - Payment method selection
        # - Order review
        # - Final confirmation
        
        return {
            "checkout_initiated": True,
            "user": user_data,
            "status": "ready_for_payment"
        }
    
    def simulate_purchase_history():
        """Simulate previous purchase history for testing."""
        return [
            {
                "order_id": "ORD-2024-001",
                "date": "2024-01-15",
                "total": "Rs. 2,500",
                "status": "Delivered",
                "items": ["Blue Top", "Summer Dress"]
            },
            {
                "order_id": "ORD-2024-002", 
                "date": "2024-01-20",
                "total": "Rs. 1,800",
                "status": "Shipped",
                "items": ["Cotton T-Shirt"]
            }
        ]
    
    return {
        "add_by_search": add_products_by_search,
        "checkout_flow": complete_checkout_flow,
        "purchase_history": simulate_purchase_history
    }


@pytest.fixture
def cart_persistence_validator():
    """
    Provide validators for cart persistence across page navigation.
    
    Returns:
        callable: Function to validate cart persistence
    """
    def validate_cart_persistence(initial_cart_data, final_cart_data):
        """
        Validate that cart data remains consistent across page navigation.
        
        Args:
            initial_cart_data: Cart data before navigation
            final_cart_data: Cart data after navigation
            
        Returns:
            dict: Validation results
        """
        results = {
            "items_count_match": len(initial_cart_data) == len(final_cart_data),
            "items_match": True,
            "totals_match": True,
            "differences": []
        }
        
        # Check if individual items match
        for i, (initial_item, final_item) in enumerate(zip(initial_cart_data, final_cart_data)):
            if initial_item.get("name") != final_item.get("name"):
                results["items_match"] = False
                results["differences"].append(f"Item {i+1} name mismatch")
            
            if initial_item.get("price") != final_item.get("price"):
                results["totals_match"] = False
                results["differences"].append(f"Item {i+1} price mismatch")
            
            if initial_item.get("quantity") != final_item.get("quantity"):
                results["items_match"] = False
                results["differences"].append(f"Item {i+1} quantity mismatch")
        
        results["overall_valid"] = (
            results["items_count_match"] and 
            results["items_match"] and 
            results["totals_match"]
        )
        
        return results
    
    return validate_cart_persistence 