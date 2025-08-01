"""
Test Data Fixtures

This module contains fixtures for generating and managing test data.
Includes both static and dynamic data generation for various test scenarios.
"""

import pytest
from datetime import datetime
from data.constants import *


@pytest.fixture
def unique_user_data():
    """
    Generate unique test user data for each test execution.
    
    Returns:
        dict: Dictionary containing unique user information
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]  # Include milliseconds
    return {
        "name": f"TestUser_{timestamp}",
        "email": f"testuser_{timestamp}@example.com",
        "password": CONSTANTS_TEST_PASSWORD,
        "timestamp": timestamp,
        "first_name": CONSTANTS_TEST_FIRST_NAME,
        "last_name": CONSTANTS_TEST_LAST_NAME,
        "company": CONSTANTS_TEST_COMPANY,
        "address": CONSTANTS_TEST_ADDRESS,
        "address2": CONSTANTS_TEST_ADDRESS2,
        "country": CONSTANTS_TEST_COUNTRY,
        "state": CONSTANTS_TEST_STATE,
        "city": CONSTANTS_TEST_CITY,
        "zipcode": CONSTANTS_TEST_ZIPCODE,
        "mobile": CONSTANTS_TEST_MOBILE
    }


@pytest.fixture
def test_user_data():
    """
    Standard test user data for consistent testing scenarios.
    
    Returns:
        dict: Dictionary containing standard test user information
    """
    return {
        "name": "QA Test User",
        "email": "qatest@example.com",
        "password": "TestPassword123!",
        "first_name": "QA",
        "last_name": "Tester",
        "company": "Quality Assurance Inc",
        "address": "456 Testing Avenue",
        "address2": "Suite 100",
        "country": "United States",
        "state": "California", 
        "city": "San Francisco",
        "zipcode": "94105",
        "mobile": "5551234567"
    }


@pytest.fixture
def contact_form_data():
    """
    Standard contact form data for form submission tests.
    
    Returns:
        dict: Dictionary containing contact form information
    """
    return {
        "name": CONSTANTS_CONTACT_NAME,
        "email": CONSTANTS_CONTACT_EMAIL,
        "subject": CONSTANTS_CONTACT_SUBJECT,
        "message": CONSTANTS_CONTACT_MESSAGE
    }


@pytest.fixture
def dynamic_contact_data(unique_user_data):
    """
    Dynamic contact form data using unique user information.
    
    Args:
        unique_user_data: Unique user data from unique_user_data fixture
        
    Returns:
        dict: Dictionary containing dynamic contact information
    """
    return {
        "name": f"Contact_{unique_user_data['name']}",
        "email": f"contact_{unique_user_data['email']}",
        "subject": f"Test Subject - {unique_user_data['timestamp']}",
        "message": f"Dynamic test message generated at {unique_user_data['timestamp']}. This message tests contact form functionality with dynamic data."
    }


@pytest.fixture
def search_terms():
    """
    Common search terms for product testing scenarios.
    
    Returns:
        dict: Dictionary of search terms for different product categories
    """
    return {
        "dress": CONSTANTS_SEARCH_TERM_DRESS,
        "top": CONSTANTS_SEARCH_TERM_TOP,
        "blue": CONSTANTS_SEARCH_TERM_BLUE,
        "women": "Women",
        "men": "Men",
        "kids": "Kids",
        "tshirt": "Tshirt",
        "jeans": "Jeans",
        "saree": "Saree"
    }


@pytest.fixture
def invalid_user_data():
    """
    Invalid user data for negative testing scenarios.
    
    Returns:
        dict: Dictionary containing various invalid data patterns
    """
    return {
        "invalid_email": "invalid-email",
        "empty_name": "",
        "empty_email": "",
        "empty_password": "",
        "short_password": "123",
        "invalid_characters": "Test<script>alert('xss')</script>User",
        "sql_injection": "'; DROP TABLE users; --",
        "long_string": "A" * 1000,
        "special_chars": "!@#$%^&*()_+-=[]{}|;':\",./<>?",
        "unicode_chars": "Tëst Üsér Nâmé 测试用户"
    }


@pytest.fixture
def brand_data():
    """
    Brand data for brand filtering tests.
    
    Returns:
        dict: Dictionary containing brand names for testing
    """
    return {
        "polo": CONSTANTS_BRAND_POLO,
        "hm": CONSTANTS_BRAND_HM,
        "madame": CONSTANTS_BRAND_MADAME,
        "brands_list": [CONSTANTS_BRAND_POLO, CONSTANTS_BRAND_HM, CONSTANTS_BRAND_MADAME]
    }


@pytest.fixture
def test_credentials():
    """
    Test credentials for login scenarios.
    
    Returns:
        dict: Dictionary containing test account credentials
    """
    return {
        "valid_email": CONSTANTS_VALID_LOGIN_EMAIL,
        "valid_password": CONSTANTS_VALID_LOGIN_PASSWORD,
        "invalid_email": "nonexistent@example.com",
        "invalid_password": "wrongpassword123"
    }


@pytest.fixture(params=[
    {"search_term": "Dress", "expected_count": 3},
    {"search_term": "Top", "expected_count": 2},
    {"search_term": "Blue", "expected_count": 1}
])
def parameterized_search_data(request):
    """
    Parameterized search data for data-driven testing.
    
    Args:
        request: pytest request object containing parameters
        
    Returns:
        dict: Dictionary with search term and expected results
    """
    return request.param


@pytest.fixture
def performance_test_data():
    """
    Data for performance testing scenarios.
    
    Returns:
        dict: Dictionary containing performance test configurations
    """
    return {
        "max_load_time": 5.0,  # seconds
        "max_search_time": 3.0,  # seconds
        "max_form_submit_time": 10.0,  # seconds
        "max_cart_operation_time": 5.0,  # seconds
        "concurrent_users": 5,
        "test_duration": 30  # seconds
    } 