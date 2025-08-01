"""
Page Object Fixtures

This module contains fixtures for creating page object instances.
All page objects are instantiated with a fresh page instance for each test.
"""

import pytest
from pages.home_page import HomePage  
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.contact_page import ContactPage
from pages.signup_page import SignupPage


@pytest.fixture
def home_page(page):
    """
    Home page object instance.
    
    Args:
        page: Page instance from page fixture
        
    Returns:
        HomePage: Home page object ready for interaction
    """
    return HomePage(page)


@pytest.fixture
def login_page(page):
    """
    Login page object instance.
    
    Args:
        page: Page instance from page fixture
        
    Returns:
        LoginPage: Login page object ready for interaction
    """
    return LoginPage(page)


@pytest.fixture
def products_page(page):
    """
    Products page object instance.
    
    Args:
        page: Page instance from page fixture
        
    Returns:
        ProductsPage: Products page object ready for interaction
    """
    return ProductsPage(page)


@pytest.fixture
def cart_page(page):
    """
    Cart page object instance.
    
    Args:
        page: Page instance from page fixture
        
    Returns:
        CartPage: Cart page object ready for interaction
    """
    return CartPage(page)


@pytest.fixture
def contact_page(page):
    """
    Contact page object instance.
    
    Args:
        page: Page instance from page fixture
        
    Returns:
        ContactPage: Contact page object ready for interaction
    """
    return ContactPage(page)


@pytest.fixture
def signup_page(page):
    """
    Signup page object instance.
    
    Args:
        page: Page instance from page fixture
        
    Returns:
        SignupPage: Signup page object ready for interaction
    """
    return SignupPage(page) 