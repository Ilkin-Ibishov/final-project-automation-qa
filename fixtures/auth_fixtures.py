"""
Authentication Fixtures

This module contains fixtures for managing user authentication states.
Provides pre-registered users, logged-in users, and logged-out users for testing.
"""

import pytest
from playwright.sync_api import expect
from data.locators import LOCATORS_ACCOUNT_DELETED_HEADER
from data.constants import CONSTANTS_ACCOUNT_DELETED_MESSAGE


@pytest.fixture
def registered_user(navigate_to_login, signup_page, unique_user_data):
    """
    Create and return a registered user for testing.
    
    This fixture handles the complete user registration process and returns
    a user that is logged in and ready for testing.
    
    Args:
        navigate_to_login: Login page from navigate_to_login fixture
        signup_page: Signup page object from signup_page fixture
        unique_user_data: Unique user data from unique_user_data fixture
        
    Returns:
        dict: Dictionary containing user data and login status
    """
    # Complete the registration process
    navigate_to_login.signup_user(unique_user_data["name"], unique_user_data["email"])
    signup_page.verify_signup_page_loaded()
    
    # Fill account details with enhanced data
    signup_page.fill_account_information(
        password=unique_user_data["password"],
        birth_day="15",
        birth_month="January", 
        birth_year="1990"
    )
    
    # Fill address details
    address_data = {
        'first_name': unique_user_data["first_name"],
        'last_name': unique_user_data["last_name"],
        'company': unique_user_data["company"],
        'address': unique_user_data["address"],
        'address2': unique_user_data["address2"],
        'country': unique_user_data["country"],
        'state': unique_user_data["state"],
        'city': unique_user_data["city"],
        'zipcode': unique_user_data["zipcode"],
        'mobile': unique_user_data["mobile"]
    }
    signup_page.fill_address_details(address_data)
    
    # Create account
    signup_page.create_account()
    signup_page.verify_account_created()
    signup_page.click_continue()
    
    return {
        "user_data": unique_user_data,
        "is_logged_in": True,
        "registration_completed": True
    }


@pytest.fixture
def logged_in_user(registered_user, home_page):
    """
    Get a user that is already logged in and verified.
    
    Args:
        registered_user: Registered user from registered_user fixture
        home_page: Home page object from home_page fixture
        
    Returns:
        dict: Dictionary containing verified logged-in user data
    """
    # Verify user is actually logged in
    home_page.verify_user_logged_in(registered_user["user_data"]["name"])
    
    return {
        **registered_user,
        "login_verified": True
    }


@pytest.fixture
def logged_out_user(registered_user, home_page):
    """
    Get a registered user that is logged out.
    
    Args:
        registered_user: Registered user from registered_user fixture
        home_page: Home page object from home_page fixture
        
    Returns:
        dict: Dictionary containing logged-out user data
    """
    # Logout the user
    home_page.click_logout()
    home_page.verify_user_logged_out()
    
    return {
        "user_data": registered_user["user_data"],
        "is_logged_in": False,
        "registration_completed": True,
        "logout_verified": True
    }


@pytest.fixture
def authenticated_session(logged_in_user):
    """
    Provide an authenticated session context for tests requiring login.
    
    Args:
        logged_in_user: Logged-in user from logged_in_user fixture
        
    Returns:
        dict: Dictionary containing session information
    """
    return {
        "user": logged_in_user["user_data"],
        "session_active": True,
        "permissions": ["read", "write", "delete"],  # Can be expanded based on user roles
        "session_type": "authenticated"
    }


@pytest.fixture
def guest_session():
    """
    Provide a guest (non-authenticated) session context for tests.
    
    Returns:
        dict: Dictionary containing guest session information
    """
    return {
        "user": None,
        "session_active": False,
        "permissions": ["read"],  # Limited permissions for guest users
        "session_type": "guest"
    }


@pytest.fixture
def multiple_users(navigate_to_login, signup_page):
    """
    Create multiple registered users for complex testing scenarios.
    
    Args:
        navigate_to_login: Login page from navigate_to_login fixture
        signup_page: Signup page object from signup_page fixture
        
    Returns:
        list: List of registered user dictionaries
    """
    users = []
    
    # Create 3 different users
    for i in range(3):
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
        
        user_data = {
            "name": f"MultiUser_{i+1}_{timestamp}",
            "email": f"multiuser_{i+1}_{timestamp}@example.com",
            "password": "TestPassword123!",
            "timestamp": timestamp
        }
        
        # Register each user
        navigate_to_login.signup_user(user_data["name"], user_data["email"])
        signup_page.verify_signup_page_loaded()
        signup_page.fill_account_details()
        signup_page.fill_address_details()
        signup_page.create_account()
        signup_page.verify_account_created()
        signup_page.click_continue()
        
        # Logout for next user
        home_page = signup_page.page.locator("//a[contains(@href, '/')]").first
        home_page.click()
        
        users.append({
            "user_data": user_data,
            "is_logged_in": False,
            "registration_completed": True
        })
    
    return users


@pytest.fixture
def user_cleanup_tracker():
    """
    Track created users for cleanup purposes.
    
    Yields:
        list: List to track users that need cleanup
    """
    created_users = []
    
    def add_user(user_data):
        created_users.append(user_data)
        return user_data
    
    yield add_user
    
    # Cleanup logic can be implemented here
    # For now, just log the created users
    if created_users:
        print(f"Created {len(created_users)} users during test execution")
        for user in created_users:
            print(f"  - User: {user.get('name', 'Unknown')} - {user.get('email', 'No email')}")


@pytest.fixture
def account_deletion_helper():
    """
    Provide helper function for account deletion with verification.
    
    Returns:
        function: Function to delete account and verify deletion
    """
    def delete_account(home_page):
        """
        Delete current user account and verify deletion.
        
        Args:
            home_page: Home page object
            
        Returns:
            bool: True if deletion was successful
        """
        try:
            home_page.click_delete_account()
            
            # Verify account deletion
            delete_header_locator = home_page.page.locator(LOCATORS_ACCOUNT_DELETED_HEADER)
            expect(delete_header_locator).to_be_visible()
            expect(delete_header_locator).to_have_text(CONSTANTS_ACCOUNT_DELETED_MESSAGE)
            
            return True
        except Exception as e:
            print(f"Account deletion failed: {e}")
            return False
    
    return delete_account 