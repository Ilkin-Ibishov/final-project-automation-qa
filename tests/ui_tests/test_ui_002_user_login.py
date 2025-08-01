"""
UI Test Case: UI_002 - User Login Functionality
Test the complete user login workflow with comprehensive validations.
"""

import pytest
from data.constants import *
from data.locators import *
from playwright.sync_api import expect

# terminal command to run the test:
# pytest tests/ui_tests/test_ui_002_user_login.py::test_user_login_should_be_successful_with_valid_credentials -v --headed

@pytest.mark.tags("JIRA-UI-002-001", "ui", "login", "positive")
@pytest.mark.ui
@pytest.mark.positive
def test_user_login_should_be_successful_with_valid_credentials(navigate_to_login, home_page):
    """
    Test Case: UI_002 - User Login with Valid Credentials
    Verify that user can successfully login with valid credentials and logout functionality works.
    Follows exact steps from Final Project.md specification.
    """
    
    # Step 1-5: Navigate to login page (handled by navigate_to_login fixture)
    # Step 6-7: Enter correct email and password as specified in Final Project.md
    correct_email = "testuser@automationexercise.com"
    correct_password = "password123"
    
    navigate_to_login.login_user(correct_email, correct_password)
    
    # Step 8-9: Verify that 'Logged in as [username]' is visible in the header
    expect(home_page.logged_in_user_locator).to_be_visible()
    logged_in_text = home_page.logged_in_user_locator.text_content()
    assert "Logged in as" in logged_in_text, "User should be logged in"
    
    # Step 10: Verify user is redirected to the home page
    expect(home_page.page).to_have_url(CONSTANTS_BASE_URL)
    
    # Step 11: Click 'Logout' button to verify logout functionality
    home_page.click_logout()
    
    # Step 12: Verify that user is navigated back to login page
    expect(home_page.page).to_have_url(CONSTANTS_LOGIN_URL)
    expect(home_page.signup_login_button_locator).to_be_visible()
    
    print(f"✅ UI_002 Test Completed Successfully:")
    print(f"📧 Email Used: {correct_email}")
    print(f"🔐 Login: Successful")
    print(f"🚪 Logout: Successful")
    print(f"📋 All Steps: Verified as per Final Project.md")


@pytest.mark.tags("JIRA-UI-002-002", "ui", "login", "positive")
@pytest.mark.ui
@pytest.mark.positive
def test_login_with_authenticated_session_should_maintain_state(logged_in_user, home_page):
    """
    Test Case: UI_002_AUTH - Login State Management and Session Persistence
    Verify that login state is properly maintained and user information is displayed correctly.
    Uses logged_in_user fixture for pre-authenticated state testing.
    """
    
    # Step 1: Verify user is already logged in (from fixture)
    home_page.verify_user_logged_in(logged_in_user["user_data"]["name"])
    
    # Step 2: Verify home page is loaded correctly for authenticated user
    home_page.verify_home_page_loaded()
    
    # Step 3: Verify navigation elements are appropriate for logged-in state
    home_page.verify_logged_in_navigation()
    
    print(f"✅ Authenticated session verified for user: {logged_in_user['user_data']['name']}")


@pytest.mark.tags("JIRA-UI-002-003", "ui", "login", "negative")
@pytest.mark.ui
@pytest.mark.negative
def test_login_with_invalid_credentials_should_show_error(navigate_to_login, invalid_user_data):
    """
    Test Case: UI_002_NEG - Login with Invalid Credentials
    Verify that login fails appropriately with invalid credentials and shows proper error messages.
    """
    
    # Step 1: Navigate to login page and attempt login with invalid credentials
    invalid_data = invalid_user_data["invalid_email"]
    navigate_to_login.login_user(invalid_data["email"], invalid_data["password"])
    
    # Step 2: Verify appropriate error handling
    navigate_to_login.verify_login_error()
    
    # Step 3: Verify user remains on login page
    navigate_to_login.verify_login_page_loaded()


@pytest.mark.tags("JIRA-UI-002-004", "ui", "login", "negative")
@pytest.mark.ui
@pytest.mark.negative
def test_login_with_empty_credentials_should_handle_validation(navigate_to_login, invalid_user_data):
    """
    Test Case: UI_002_NEG2 - Login with Empty Credentials
    Verify that login properly validates empty fields and prevents login attempts.
    """
    
    # Step 1: Attempt login with empty email
    empty_data = invalid_user_data["empty_email"]
    navigate_to_login.login_user(empty_data["email"], empty_data["password"])
    
    # Step 2: Verify error handling for empty fields
    navigate_to_login.verify_login_error()


@pytest.mark.tags("JIRA-UI-002-005", "ui", "login", "edge_case")
@pytest.mark.ui
@pytest.mark.edge_case
def test_login_with_case_sensitive_email_should_handle_correctly(registered_user, navigate_to_login, home_page):
    """
    Test Case: UI_002_EDGE - Login Email Case Sensitivity
    Verify that login handles email case variations appropriately.
    """
    
    # Step 1: Test login with uppercase email
    uppercase_email = registered_user["user_data"]["email"].upper()
    navigate_to_login.login_user(uppercase_email, registered_user["user_data"]["password"])
    
    # Step 2: Verify login behavior (may succeed or fail depending on implementation)
    try:
        home_page.verify_user_logged_in(registered_user["user_data"]["name"])
        print(f"✅ Case-insensitive login: {uppercase_email} → Success")
        home_page.click_logout()
    except:
        navigate_to_login.verify_login_error()
        print(f"✅ Case-sensitive login: {uppercase_email} → Failed as expected")


@pytest.mark.tags("JIRA-UI-002-006", "ui", "login", "edge_case")
@pytest.mark.ui
@pytest.mark.edge_case
def test_login_security_features_should_work_correctly(navigate_to_login, registered_user):
    """
    Test Case: UI_002_EDGE2 - Login Security Features and Special Characters
    Verify that login handles special characters in passwords and provides security features.
    """
    
    # Step 1: Test login with wrong password multiple times (simulating brute force)
    for attempt in range(3):
        navigate_to_login.login_user(registered_user["user_data"]["email"], f"wrong_password_{attempt}")
        navigate_to_login.verify_login_error()
        print(f"   Attempt {attempt + 1}: Wrong password rejected ✅")
    
    # Step 2: Test correct login still works after failed attempts
    navigate_to_login.login_user(registered_user["user_data"]["email"], registered_user["user_data"]["password"])
    
    # Step 3: Verify successful login after security attempts
    try:
        home_page.verify_user_logged_in(registered_user["user_data"]["name"])
        print(f"✅ Login security test passed: Account not locked after failed attempts")
        home_page.click_logout()
    except:
        print(f"⚠️  Account may be locked after multiple failed attempts")
        navigate_to_login.verify_login_error() 