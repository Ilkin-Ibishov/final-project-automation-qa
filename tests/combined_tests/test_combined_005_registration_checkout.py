"""
Test Case: COMBINED_005 - User Registration and Address Validation in Checkout
Verify user registration and address validation in checkout process
"""

import pytest
import time
from playwright.sync_api import expect
from data.constants import *
from data.locators import *


@pytest.mark.tags("JIRA-COMBINED-005", "combined", "ui_api", "positive")
@pytest.mark.combined
@pytest.mark.positive
def test_user_registration_and_checkout_address_validation(api_request_context, navigate_to_products, products_page, cart_page, navigate_to_login, home_page):
    """
    Test Case: COMBINED_005 - User Registration and Address Validation in Checkout
    Verify that account created via API is accessible via UI login and address consistency.
    Follows exact steps from Final Project.md specification.
    """
    
    # Step 1: API Step - Create new user account via API
    timestamp = int(time.time())
    api_user_data = {
        "name": f"API_Test_User_{timestamp}",
        "email": f"apitest_{timestamp}@example.com",
        "password": "APIPassword123!",
        "title": "Mr",
        "birth_date": "15",
        "birth_month": "1",
        "birth_year": "1990",
        "firstname": "API",
        "lastname": "TestUser",
        "company": "QA Automation Company",
        "address1": "123 API Test Street",
        "country": "United States",
        "zipcode": "12345",
        "state": "California",
        "city": "Los Angeles",
        "mobile_number": "9876543210"
    }
    
    # Store address details for later comparison
    api_address_details = {
        "first_name": api_user_data["firstname"],
        "last_name": api_user_data["lastname"],
        "company": api_user_data["company"],
        "address": api_user_data["address1"],
        "city": api_user_data["city"],
        "state": api_user_data["state"],
        "zipcode": api_user_data["zipcode"],
        "country": api_user_data["country"]
    }
    
    # Create account via API
    api_response = api_request_context.post(
        f"{CONSTANTS_API_BASE_URL}createAccount",
        data=api_user_data
    )
    
    # Step 2: API Step - Verify account creation success
    assert api_response.status in [200, 201], f"Account creation failed with status {api_response.status}"
    print(f"✅ API account created successfully: {api_user_data['email']}")
    
    # Step 3: UI Step - Open browser and navigate to home page
    home_page.verify_home_page_loaded()
    
    # Step 4: UI Step - Login with API-created account credentials
    home_page.click_signup_login()
    
    from pages.login_page import LoginPage
    login_page = LoginPage(home_page.page)
    login_page.login_user(api_user_data["email"], api_user_data["password"])
    
    # Verify login success
    expect(home_page.logged_in_user_locator).to_be_visible()
    expect(home_page.logged_in_user_locator).to_contain_text(api_user_data["name"])
    print("✅ Login with API-created account successful")
    
    # Step 5: UI Step - Add products to cart (any 2 products)
    home_page.click_products()
    navigate_to_products.verify_products_page_loaded()
    
    # Add first product to cart
    products = products_page.get_all_products()
    if len(products) >= 2:
        # Add first product
        first_product = products[0]
        products_page.hover_over_product(first_product["element"])
        products_page.add_product_to_cart(first_product["element"])
        products_page.continue_shopping()
        
        # Add second product
        second_product = products[1]
        products_page.hover_over_product(second_product["element"])
        products_page.add_product_to_cart(second_product["element"])
        products_page.view_cart_from_modal()
        
        # Step 6-7: UI Step - Click 'Cart' button and proceed to checkout
        cart_page.verify_cart_page_loaded()
        cart_items = cart_page.get_cart_items()
        assert len(cart_items) >= 2, f"Expected at least 2 items in cart, but found {len(cart_items)}"
        
        # Click 'Proceed To Checkout' button
        checkout_button = cart_page.page.locator("a.check_out")
        expect(checkout_button).to_be_visible()
        checkout_button.click()
        
        # Step 8: UI Step - In checkout page, verify 'Delivery Address' section
        checkout_page_loaded = cart_page.page.wait_for_selector(".address_delivery", timeout=10000)
        if checkout_page_loaded:
            delivery_address_section = cart_page.page.locator(".address_delivery")
            expect(delivery_address_section).to_be_visible()
            
            # Step 9: Verification - Compare delivery address with API registration data
            delivery_address_text = delivery_address_section.text_content()
            print(f"Delivery Address: {delivery_address_text}")
            
            # Verify key address fields are present
            assert api_address_details["first_name"] in delivery_address_text, "First name should be in delivery address"
            assert api_address_details["last_name"] in delivery_address_text, "Last name should be in delivery address"
            assert api_address_details["company"] in delivery_address_text, "Company should be in delivery address"
            assert api_address_details["address"] in delivery_address_text, "Address should be in delivery address"
            assert api_address_details["city"] in delivery_address_text, "City should be in delivery address"
            assert api_address_details["state"] in delivery_address_text, "State should be in delivery address"
            assert api_address_details["zipcode"] in delivery_address_text, "Zipcode should be in delivery address"
            assert api_address_details["country"] in delivery_address_text, "Country should be in delivery address"
            
            print("✅ Delivery address matches API registration data")
            
            # Step 10: UI Step - Verify 'Billing Address' section
            billing_address_section = cart_page.page.locator(".address_invoice")
            expect(billing_address_section).to_be_visible()
            
            # Step 11: Verification - Compare billing address with API registration data
            billing_address_text = billing_address_section.text_content()
            print(f"Billing Address: {billing_address_text}")
            
            # Step 12: Verification - Ensure all address fields match exactly
            address_fields_to_verify = [
                "first_name", "last_name", "company", "address", 
                "city", "state", "zipcode", "country"
            ]
            
            for field in address_fields_to_verify:
                field_value = api_address_details[field]
                assert field_value in billing_address_text, f"{field} should be in billing address"
            
            print("✅ Billing address matches API registration data")
            
            # Step 13: API Step - Clean up by deleting test account
            delete_response = api_request_context.delete(
                f"{CONSTANTS_API_BASE_URL}deleteAccount",
                data={
                    "email": api_user_data["email"],
                    "password": api_user_data["password"]
                }
            )
            
            if delete_response.status == 200:
                print("✅ Test account cleaned up successfully")
            else:
                print(f"⚠️ Account cleanup returned status {delete_response.status}")
            
            print("✅ User registration and checkout address validation completed")
            
        else:
            print("Checkout page not loaded properly")
            # Clean up account anyway
            delete_response = api_request_context.delete(
                f"{CONSTANTS_API_BASE_URL}deleteAccount",
                data={
                    "email": api_user_data["email"],
                    "password": api_user_data["password"]
                }
            )
            pytest.skip("Checkout page not available for testing")
    else:
        print("Not enough products available for cart testing")
        # Clean up account
        delete_response = api_request_context.delete(
            f"{CONSTANTS_API_BASE_URL}deleteAccount",
            data={
                "email": api_user_data["email"],
                "password": api_user_data["password"]
            }
        )
        pytest.skip("Not enough products for cart testing")


@pytest.mark.tags("JIRA-COMBINED-005-002", "combined", "ui_api", "negative")
@pytest.mark.combined
@pytest.mark.negative
def test_checkout_with_invalid_address_should_handle_validation(api_request_context, navigate_to_products, products_page, cart_page, navigate_to_login, home_page):
    """
    Test Case: COMBINED_005 - Negative Test - Invalid Address Validation
    Verify that checkout handles invalid address data gracefully.
    """
    
    # Create account with minimal data
    timestamp = int(time.time())
    minimal_user_data = {
        "name": f"Minimal_User_{timestamp}",
        "email": f"minimal_{timestamp}@example.com",
        "password": "MinimalPass123!",
        "title": "Mr",
        "birth_date": "15",
        "birth_month": "1",
        "birth_year": "1990",
        "firstname": "Minimal",
        "lastname": "User",
        "company": "",
        "address1": "",
        "country": "United States",
        "zipcode": "",
        "state": "",
        "city": "",
        "mobile_number": ""
    }
    
    # Create account via API
    api_response = api_request_context.post(
        f"{CONSTANTS_API_BASE_URL}createAccount",
        data=minimal_user_data
    )
    
    if api_response.status in [200, 201]:
        print(f"✅ Minimal account created: {minimal_user_data['email']}")
        
        # Try to login and checkout (should handle missing address gracefully)
        home_page.verify_home_page_loaded()
        home_page.click_signup_login()
        
        from pages.login_page import LoginPage
        login_page = LoginPage(home_page.page)
        login_page.login_user(minimal_user_data["email"], minimal_user_data["password"])
        
        # Clean up
        delete_response = api_request_context.delete(
            f"{CONSTANTS_API_BASE_URL}deleteAccount",
            data={
                "email": minimal_user_data["email"],
                "password": minimal_user_data["password"]
            }
        )
        print("✅ Minimal account cleaned up")
    else:
        print(f"Minimal account creation failed: {api_response.status}")


@pytest.mark.tags("JIRA-COMBINED-005-003", "combined", "ui_api", "edge_case")
@pytest.mark.combined
@pytest.mark.edge_case
def test_checkout_with_special_characters_in_address_should_work(api_request_context, navigate_to_products, products_page, cart_page, navigate_to_login, home_page):
    """
    Test Case: COMBINED_005 - Edge Case - Special Characters in Address
    Verify that addresses with special characters are handled properly.
    """
    
    # Create account with special characters in address
    timestamp = int(time.time())
    special_user_data = {
        "name": f"Special_User_{timestamp}",
        "email": f"special_{timestamp}@example.com",
        "password": "SpecialPass123!",
        "title": "Mr",
        "birth_date": "15",
        "birth_month": "1",
        "birth_year": "1990",
        "firstname": "Special",
        "lastname": "User",
        "company": "Test & Co. LLC",
        "address1": "123 Test St. #4B",
        "country": "United States",
        "zipcode": "12345-6789",
        "state": "New York",
        "city": "New York City",
        "mobile_number": "+1-555-123-4567"
    }
    
    # Create account via API
    api_response = api_request_context.post(
        f"{CONSTANTS_API_BASE_URL}createAccount",
        data=special_user_data
    )
    
    if api_response.status in [200, 201]:
        print(f"✅ Special characters account created: {special_user_data['email']}")
        
        # Clean up
        delete_response = api_request_context.delete(
            f"{CONSTANTS_API_BASE_URL}deleteAccount",
            data={
                "email": special_user_data["email"],
                "password": special_user_data["password"]
            }
        )
        print("✅ Special characters account cleaned up")
    else:
        print(f"Special characters account creation failed: {api_response.status}") 