"""
Navigation Fixtures

This module contains fixtures for navigating to different pages and verifying they are loaded.
These fixtures eliminate repetitive navigation code in tests.
"""

import pytest


@pytest.fixture
def navigate_to_home(home_page):
    """
    Navigate to home page and verify it's loaded.
    
    Args:
        home_page: Home page object from home_page fixture
        
    Returns:
        HomePage: Home page object with verified loaded state
    """
    home_page.goto()
    home_page.verify_home_page_loaded()
    return home_page


@pytest.fixture
def navigate_to_login(home_page, login_page):
    """
    Navigate to login page via home page and verify it's loaded.
    
    Args:
        home_page: Home page object from home_page fixture
        login_page: Login page object from login_page fixture
        
    Returns:
        LoginPage: Login page object with verified loaded state
    """
    home_page.goto()
    home_page.verify_home_page_loaded()
    home_page.click_signup_login()
    login_page.verify_login_page_loaded()
    return login_page


@pytest.fixture
def navigate_to_products(home_page, products_page):
    """
    Navigate to products page via home page and verify it's loaded.
    
    Args:
        home_page: Home page object from home_page fixture
        products_page: Products page object from products_page fixture
        
    Returns:
        ProductsPage: Products page object with verified loaded state
    """
    home_page.goto()
    home_page.verify_home_page_loaded()
    home_page.click_products()
    products_page.verify_products_page_loaded()
    return products_page


@pytest.fixture
def navigate_to_contact(home_page, contact_page):
    """
    Navigate to contact page via home page and verify it's loaded.
    
    Args:
        home_page: Home page object from home_page fixture
        contact_page: Contact page object from contact_page fixture
        
    Returns:
        ContactPage: Contact page object with verified loaded state
    """
    home_page.goto()
    home_page.verify_home_page_loaded()
    home_page.click_contact_us()
    contact_page.verify_contact_page_loaded()
    return contact_page


@pytest.fixture
def navigate_to_cart(home_page, cart_page):
    """
    Navigate to cart page via home page and verify it's loaded.
    
    Args:
        home_page: Home page object from home_page fixture
        cart_page: Cart page object from cart_page fixture
        
    Returns:
        CartPage: Cart page object with verified loaded state
    """
    home_page.goto()
    home_page.verify_home_page_loaded()
    home_page.click_cart()
    cart_page.verify_cart_page_loaded()
    return cart_page


@pytest.fixture
def navigate_to_products_via_search(navigate_to_products, search_terms):
    """
    Navigate to products page and perform a search.
    
    Args:
        navigate_to_products: Products page from navigate_to_products fixture
        search_terms: Search terms from search_terms fixture
        
    Returns:
        ProductsPage: Products page with search results loaded
    """
    # Perform default search with "dress"
    navigate_to_products.search_product(search_terms["dress"])
    navigate_to_products.verify_search_results_displayed(search_terms["dress"])
    return navigate_to_products 