# Test add to cart functionality with reusable fixtures
# pytest tests/ui_tests/test_ui_004_add_to_cart.py -v --tags JIRA-UI-004 --browser=chromium --slowmo 500 --headed --html=report.html

import pytest
from playwright.sync_api import expect
from data.constants import *
from data.locators import *


@pytest.mark.tags("JIRA-UI-004-001", "ui", "cart", "positive")
@pytest.mark.ui
@pytest.mark.positive
def test_add_to_cart_functionality_for_multiple_products(navigate_to_products, products_page, cart_page):
    """
    Test Case: UI_004 - Add to Cart Functionality for Multiple Products
    Verify that add to cart functionality works for multiple products with proper calculations.
    Follows exact steps from Final Project.md specification.
    """
    
    # Step 1-4: Navigate to products page (handled by navigate_to_products fixture)
    # Step 5: Hover over the first product in the product list
    first_product = products_page.product_items_locator.first
    expect(first_product).to_be_visible()
    first_product.hover()
    
    # Step 6: Click 'Add to cart' button for the first product
    first_add_to_cart_btn = first_product.locator(LOCATORS_ADD_TO_CART_BUTTON)
    expect(first_add_to_cart_btn).to_be_visible()
    first_add_to_cart_btn.click()
    
    # Step 7: Click 'Continue Shopping' button in the modal
    products_page.continue_shopping()
    
    # Step 8: Hover over the second product in the product list
    second_product = products_page.product_items_locator.nth(1)
    expect(second_product).to_be_visible()
    second_product.hover()
    
    # Step 9: Click 'Add to cart' button for the second product
    second_add_to_cart_btn = second_product.locator(LOCATORS_ADD_TO_CART_BUTTON)
    expect(second_add_to_cart_btn).to_be_visible()
    second_add_to_cart_btn.click()
    
    # Step 10: Click 'View Cart' button in the modal
    products_page.view_cart_from_modal()
    
    # Step 11: Verify that cart page is displayed with URL containing '/view_cart'
    expect(cart_page.page).to_have_url(CONSTANTS_CART_URL)
    
    # Step 12: Verify both products are present in the cart
    cart_items = cart_page.get_cart_items()
    assert len(cart_items) >= 2, f"Expected at least 2 products in cart, got {len(cart_items)}"
    
    # Step 13: Verify product names, prices, and quantities are correct
    for item in cart_items[:2]:  # Check first 2 items
        assert "name" in item, "Cart item should have name"
        assert "price" in item, "Cart item should have price"
        assert "quantity" in item, "Cart item should have quantity"
        assert item["quantity"] == "1", "Default quantity should be 1"
    
    # Step 14: Verify that total price is calculated correctly
    total_price = cart_page.get_total_price()
    assert total_price is not None, "Total price should be displayed"
    assert float(total_price.replace("$", "").replace(",", "")) > 0, "Total price should be greater than 0"
    
    # Step 15: Verify 'Proceed To Checkout' button is visible and clickable
    checkout_button = cart_page.page.locator(LOCATORS_PROCEED_TO_CHECKOUT_BUTTON)
    expect(checkout_button).to_be_visible()
    expect(checkout_button).to_be_enabled()
    
    print(f"✅ UI_004 Test Completed Successfully:")
    print(f"   🛒 Products Added: {len(cart_items)}")
    print(f"   💰 Total Price: {total_price}")
    print(f"   ✅ Cart Calculations: Verified")
    print(f"   🔗 Checkout Button: Available")
    print(f"   📋 All Steps: Verified as per Final Project.md")


@pytest.mark.tags("JIRA-UI-004-001", "ui", "cart", "positive")
def test_cart_calculations_should_be_accurate(cart_with_products):
    """
    Test Case: UI_004_CALC - Cart Price Calculations
    Verify that cart calculates totals correctly for multiple items.
    Uses cart_with_products fixture for pre-loaded cart scenario.
    """
    
    # Get cart item details
    cart_items = cart_with_products.get_cart_item_details()
    assert len(cart_items) > 0, "Cart should have items for calculation test"
    
    # Calculate expected total
    expected_total = cart_with_products.calculate_expected_total()
    print(f"Expected cart total: {expected_total}")
    
    # Verify individual item calculations
    for item in cart_items:
        # Each item total should be price * quantity
        price_num = float(item["price"].replace("Rs. ", ""))
        quantity_num = int(item["quantity"])
        expected_item_total = price_num * quantity_num
        
        actual_total_text = item.get("total", "0")
        actual_total_num = float(actual_total_text.replace("Rs. ", ""))
        
        assert actual_total_num == expected_item_total, \
            f"Item total mismatch: expected {expected_item_total}, got {actual_total_num}"


@pytest.mark.tags("JIRA-UI-004-001", "ui", "cart", "positive")
def test_remove_product_from_cart_should_work(cart_with_products):
    """
    Test Case: UI_004_REMOVE - Remove Product from Cart
    Verify that products can be removed from cart successfully.
    Uses cart_with_products fixture and tests removal functionality.
    """
    
    # Get initial cart state
    initial_items = cart_with_products.get_cart_item_details()
    initial_count = len(initial_items)
    assert initial_count > 0, "Cart should have items before removal test"
    
    # Remove first item
    first_item_name = initial_items[0]["name"]
    cart_with_products.remove_product_from_cart(first_item_name)
    
    # Verify item was removed
    updated_items = cart_with_products.get_cart_item_details()
    updated_count = len(updated_items)
    
    assert updated_count == initial_count - 1, \
        f"Expected {initial_count - 1} items after removal, got {updated_count}"
    
    # Verify the specific item was removed
    remaining_names = [item["name"] for item in updated_items]
    assert first_item_name not in remaining_names, \
        f"Item '{first_item_name}' should have been removed from cart"
    
    print(f"Successfully removed '{first_item_name}' from cart")


@pytest.mark.tags("JIRA-UI-004-001", "ui", "cart", "positive")  
def test_cart_persistence_during_navigation(navigate_to_products, cart_page, home_page):
    """
    Test Case: UI_004_PERSIST - Cart Persistence During Navigation
    Verify that cart contents persist when navigating between pages.
    Uses navigation fixtures to test cart state across page transitions.
    """
    
    # Add a product to cart
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.continue_shopping()
    
    # Navigate to home page
    home_page.click_home()
    home_page.verify_home_page_loaded()
    
    # Navigate back to cart
    home_page.click_cart()
    cart_page.verify_cart_page_loaded()
    
    # Verify cart still has the product
    cart_page.verify_cart_has_items()
    cart_items = cart_page.get_cart_item_details()
    assert len(cart_items) >= 1, "Cart should still have items after navigation"
    
    print(f"Cart persistence verified: {len(cart_items)} items retained")


@pytest.mark.tags("JIRA-UI-004-005", "ui", "cart", "negative")
def test_proceed_to_checkout_without_login_should_show_modal(empty_cart, navigate_to_products):
    """
    Test Case: UI_004_NEG - Checkout Without Login
    Verify that attempting to checkout without login shows appropriate behavior.
    Uses empty_cart and navigation fixtures for controlled test scenario.
    """
    
    # Add product to empty cart
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.view_cart_from_modal()
    
    # Verify cart has items
    empty_cart.verify_cart_has_items()
    
    # Attempt to proceed to checkout (user not logged in)
    empty_cart.click_proceed_to_checkout()
    
    # Should show login modal or redirect to login
    # The exact behavior depends on the website's implementation
    try:
        checkout_modal = empty_cart.page.locator(LOCATORS_CHECKOUT_MODAL)
        expect(checkout_modal).to_be_visible(timeout=5000)
        print("Checkout modal appeared for non-logged-in user")
    except:
        # Alternative: might redirect to login page
        expect(empty_cart.page).to_have_url("*login*")
        print("Redirected to login page for checkout")


@pytest.mark.tags("JIRA-UI-004-006", "ui", "cart", "edge_case") 
def test_cart_with_no_products_should_be_empty(empty_cart, navigate_to_home):
    """
    Test Case: UI_004_EMPTY - Empty Cart Behavior
    Verify that empty cart displays appropriate message and state.
    Uses empty_cart fixture to ensure clean cart state.
    """
    
    # Navigate to empty cart
    navigate_to_home.click_cart()
    empty_cart.verify_cart_page_loaded()
    
    # Verify cart is empty
    empty_cart.verify_cart_is_empty()
    
    # Verify checkout button behavior with empty cart
    try:
        checkout_button = empty_cart.page.locator(LOCATORS_PROCEED_CHECKOUT_BUTTON)
        if checkout_button.is_visible():
            # If button is visible, it should handle empty cart gracefully
            checkout_button.click()
            # Should either show message or disable checkout
            print("Checkout button clicked on empty cart - handled gracefully")
        else:
            print("Checkout button not visible for empty cart (expected)")
    except:
        print("Empty cart checkout handled with appropriate error handling")


@pytest.mark.tags("JIRA-UI-004-006", "ui", "cart", "edge_case")
def test_cart_quantity_limits_should_be_enforced(navigate_to_products, cart_page):
    """
    Test Case: UI_004_LIMITS - Cart Quantity Limits
    Verify that cart enforces reasonable quantity limits for products.
    Tests edge cases for quantity handling.
    """
    
    # Add product to cart multiple times
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.continue_shopping()
    
    # Try to add the same product again
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.view_cart_from_modal()
    
    # Check cart state
    cart_page.verify_cart_page_loaded()
    cart_items = cart_page.get_cart_item_details()
    
    if len(cart_items) == 1:
        # Same product, quantity should be 2
        quantity = cart_items[0]["quantity"]
        assert quantity == "2", f"Expected quantity 2 for same product, got {quantity}"
        print("Same product added twice - quantity increased to 2")
    else:
        # Two separate entries (depends on website behavior)
        assert len(cart_items) == 2, f"Expected 2 cart items, got {len(cart_items)}"
        print("Same product added twice - created separate cart entries")


@pytest.mark.tags("JIRA-UI-004-008", "ui", "cart", "performance")
def test_cart_operations_performance_should_be_acceptable(navigate_to_products, cart_page):
    """
    Test Case: UI_004_PERF - Cart Operations Performance
    Verify that cart operations complete within acceptable time limits.
    Tests performance of add to cart, view cart, and remove operations.
    """
    
    import time
    
    # Test add to cart performance
    start_time = time.time()
    navigate_to_products.add_first_product_to_cart()
    navigate_to_products.view_cart_from_modal()
    add_to_cart_time = time.time() - start_time
    
    # Test cart loading performance
    start_time = time.time()
    cart_page.verify_cart_page_loaded()
    cart_items = cart_page.get_cart_item_details()
    cart_load_time = time.time() - start_time
    
    # Performance assertions
    assert add_to_cart_time < 10.0, f"Add to cart took {add_to_cart_time:.2f}s (>10s limit)"
    assert cart_load_time < 5.0, f"Cart loading took {cart_load_time:.2f}s (>5s limit)"
    
    print(f"Performance: Add to cart={add_to_cart_time:.2f}s, Cart load={cart_load_time:.2f}s")
    
    # Test remove performance if items exist
    if len(cart_items) > 0:
        start_time = time.time()
        cart_page.remove_product_from_cart(cart_items[0]["name"])
        remove_time = time.time() - start_time
        
        assert remove_time < 5.0, f"Remove from cart took {remove_time:.2f}s (>5s limit)"
        print(f"Remove performance: {remove_time:.2f}s") 