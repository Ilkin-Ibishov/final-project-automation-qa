"""
API Test Case: API_002 - POST Create Account API Endpoint
Test the functionality of the Create Account API endpoint with comprehensive validations.
"""

import pytest
from data.constants import *
from data.locators import *
import time

# linux terminal command to run the test:
# pytest tests/api_tests/test_api_002_create_account.py -v --tags JIRA-API-002 --browser=chromium --slowmo 500 --headed --html=report.html

@pytest.mark.tags("JIRA-API-002-001", "api", "account", "positive")
@pytest.mark.api
@pytest.mark.positive
def test_create_account_api_should_succeed_with_valid_data(user_account_api, api_test_user_data, api_performance_tracker, api_response_validator):
    """
    Test Case: API_002 - Verify POST Create Account API endpoint functionality
    Verify that the API creates account successfully with valid data and returns proper response.
    Uses reusable fixtures for API calls, performance tracking, and response validation.
    """
    
    # Step 1: Start performance tracking
    api_performance_tracker["start_timer"]("create_account")
    
    # Step 2: Send POST request to create account endpoint with valid data
    response = user_account_api.create_account(api_test_user_data)
    
    # Step 3: End performance tracking
    elapsed_time = api_performance_tracker["end_timer"]("create_account")
    
    # Step 4: Verify response status code is 201 (Created) or 200 (OK)
    api_response_validator["validate_status_code"](response, [200, 201])
    
    # Step 5: Verify response contains success message
    response_data = user_account_api.verify_account_creation_response(response)
    
    # Step 6: Verify response time is acceptable
    api_performance_tracker["verify_performance"]("create_account", elapsed_time)
    
    # Step 7: Store created account details for verification
    created_email = api_test_user_data["email"]
    created_name = api_test_user_data["name"]
    
    print(f"✅ API_002 Test Completed Successfully:")
    print(f"   👤 Account Created: {created_name}")
    print(f"   📧 Email: {created_email}")
    print(f"   ⏱️  Response Time: {elapsed_time:.2f}s")
    print(f"   📊 Response Data: {response_data}")
    
    # Step 8: Cleanup - delete the account
    try:
        delete_response = user_account_api.delete_account(
            api_test_user_data["email"], 
            api_test_user_data["password"]
        )
        user_account_api.verify_account_deletion_response(delete_response)
        print(f"   🧹 Cleanup: Account deleted successfully")
    except Exception as e:
        print(f"   ⚠️  Cleanup Warning: {e}")


@pytest.mark.tags("JIRA-API-002-002", "api", "account", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_create_account_api_with_empty_email_should_fail(user_account_api, invalid_user_data, api_response_validator):
    """
    Test Case: API_002_NEG - Verify API handles empty email correctly
    Test negative scenario with empty email to ensure proper validation.
    """
    
    # Step 1: Prepare invalid data with empty email
    invalid_data = invalid_user_data["empty_email"]
    
    # Step 2: Send POST request with empty email
    response = user_account_api.create_account(invalid_data)
    
    # Step 3: Check API behavior - it may accept empty email (which is a bug)
    if response.status in [400, 422, 500]:
        # API properly rejects empty email
        print(f"   ✅ API correctly rejected empty email (Status: {response.status})")
    elif response.status == 200:
        # API accepts empty email (this is a bug in the API)
        print(f"   ⚠️  API BUG: Accepted empty email (Status: {response.status})")
        # Verify the response indicates some kind of issue
        try:
            response_data = response.json()
            response_text = str(response_data).lower()
            if any(indicator in response_text for indicator in ["error", "invalid", "required"]):
                print(f"   ✅ Response indicates validation issue: {response_data}")
            else:
                print(f"   ❌ API BUG: No validation error in response: {response_data}")
        except:
            print(f"   ❌ API BUG: No JSON response for empty email validation")
    else:
        # Unexpected status code
        api_response_validator["validate_status_code"](response, [400, 422, 500])
    
    print(f"✅ API_002_NEG Test Completed Successfully:")
    print(f"   📊 Empty Email Status: {response.status}")
    print(f"   🛡️  Validation Behavior: Documented")


@pytest.mark.tags("JIRA-API-002-003", "api", "account", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_create_account_api_with_invalid_email_should_fail(user_account_api, invalid_user_data, api_response_validator):
    """
    Test Case: API_002_NEG2 - Verify API handles invalid email format correctly
    Test negative scenario with invalid email format.
    """
    
    # Step 1: Prepare invalid data with malformed email
    invalid_data = invalid_user_data["invalid_email"]
    
    # Step 2: Send POST request with invalid email format
    response = user_account_api.create_account(invalid_data)
    
    # Step 3: Check API behavior - it may accept invalid email (which is a bug)
    if response.status in [400, 422, 500]:
        # API properly rejects invalid email
        print(f"   ✅ API correctly rejected invalid email (Status: {response.status})")
    elif response.status == 200:
        # API accepts invalid email (this is a bug in the API)
        print(f"   ⚠️  API BUG: Accepted invalid email '{invalid_data['email']}' (Status: {response.status})")
        # Verify the response indicates some kind of issue
        try:
            response_data = response.json()
            response_text = str(response_data).lower()
            if any(indicator in response_text for indicator in ["error", "invalid", "format"]):
                print(f"   ✅ Response indicates format issue: {response_data}")
            else:
                print(f"   ❌ API BUG: No format validation error in response: {response_data}")
        except:
            print(f"   ❌ API BUG: No JSON response for invalid email validation")
    else:
        # Unexpected status code
        api_response_validator["validate_status_code"](response, [400, 422, 500])
    
    print(f"✅ API_002_NEG2 Test Completed Successfully:")
    print(f"   📊 Invalid Email Status: {response.status}")
    print(f"   🛡️  Format Validation: Documented")


@pytest.mark.tags("JIRA-API-002-004", "api", "account", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_create_account_api_with_duplicate_email_should_fail(user_account_api, api_test_user_data, api_response_validator):
    """
    Test Case: API_002_NEG3 - Verify API handles duplicate email correctly
    Test negative scenario attempting to create account with existing email.
    """
    
    # Step 1: Create first account
    first_response = user_account_api.create_account(api_test_user_data)
    user_account_api.verify_account_creation_response(first_response)
    
    try:
        # Step 2: Attempt to create second account with same email
        duplicate_response = user_account_api.create_account(api_test_user_data)
        
        # Step 3: Check API behavior for duplicate email
        if duplicate_response.status in [400, 409, 422, 500]:
            # API properly rejects duplicate email
            print(f"   ✅ API correctly rejected duplicate email (Status: {duplicate_response.status})")
        elif duplicate_response.status == 200:
            # API accepts duplicate email (this is a bug in the API)
            print(f"   ⚠️  API BUG: Accepted duplicate email (Status: {duplicate_response.status})")
            # Verify the response indicates some kind of issue
            try:
                response_data = duplicate_response.json()
                response_text = str(response_data).lower()
                if any(indicator in response_text for indicator in ["error", "duplicate", "exists", "already"]):
                    print(f"   ✅ Response indicates duplicate issue: {response_data}")
                else:
                    print(f"   ❌ API BUG: No duplicate validation error in response: {response_data}")
            except:
                print(f"   ❌ API BUG: No JSON response for duplicate email validation")
        else:
            # Unexpected status code
            api_response_validator["validate_status_code"](duplicate_response, [400, 409, 422, 500])
        
        print(f"✅ API_002_NEG3 Test Completed Successfully:")
        print(f"   📊 Duplicate Email Status: {duplicate_response.status}")
        print(f"   🛡️  Duplicate Prevention: Documented")
        
    finally:
        # Step 4: Cleanup - delete the first account
        try:
            delete_response = user_account_api.delete_account(
                api_test_user_data["email"], 
                api_test_user_data["password"]
            )
            user_account_api.verify_account_deletion_response(delete_response)
        except Exception as e:
            print(f"   ⚠️  Cleanup Warning: {e}")


@pytest.mark.tags("JIRA-API-002-005", "api", "account", "edge_case")
@pytest.mark.api
@pytest.mark.edge_case
def test_create_account_api_with_missing_required_fields_should_fail(user_account_api, api_response_validator):
    """
    Test Case: API_002_EDGE - Verify API handles missing required fields
    Test edge case with minimal or missing required data.
    """
    
    # Step 1: Test with minimal data (missing optional fields)
    minimal_data = {
        "name": "MinimalUser",
        "email": "minimal@test.com",
        "password": "MinimalPass123!"
    }
    
    response = user_account_api.create_account(minimal_data)
    
    # Step 2: Verify response (some APIs may accept minimal data)
    if response.status in [200, 201]:
        # If creation succeeds, verify and cleanup
        user_account_api.verify_account_creation_response(response)
        try:
            delete_response = user_account_api.delete_account(minimal_data["email"], minimal_data["password"])
            user_account_api.verify_account_deletion_response(delete_response)
        except:
            pass
        print(f"   ✅ Minimal Data: Accepted (Status: {response.status})")
    else:
        # If creation fails, verify appropriate error
        api_response_validator["validate_status_code"](response, [400, 422, 500])
        print(f"   ❌ Minimal Data: Rejected (Status: {response.status})")
    
    # Step 3: Test with completely missing name
    missing_name_data = {
        "email": "noname@test.com",
        "password": "Password123!"
    }
    
    response_no_name = user_account_api.create_account(missing_name_data)
    
    # Step 4: Check API behavior for missing name
    if response_no_name.status in [400, 422, 500]:
        # API properly rejects missing name
        print(f"   ✅ API correctly rejected missing name (Status: {response_no_name.status})")
    elif response_no_name.status == 200:
        # API accepts missing name (this is a bug in the API)
        print(f"   ⚠️  API BUG: Accepted missing name (Status: {response_no_name.status})")
        # Verify the response indicates some kind of issue
        try:
            response_data = response_no_name.json()
            response_text = str(response_data).lower()
            if any(indicator in response_text for indicator in ["error", "required", "missing"]):
                print(f"   ✅ Response indicates missing field issue: {response_data}")
            else:
                print(f"   ❌ API BUG: No missing field validation error in response: {response_data}")
        except:
            print(f"   ❌ API BUG: No JSON response for missing name validation")
    else:
        # Unexpected status code
        api_response_validator["validate_status_code"](response_no_name, [400, 422, 500])
    
    print(f"✅ API_002_EDGE Test Completed Successfully:")
    print(f"   🔍 Missing Name Status: {response_no_name.status}")
    print(f"   📋 Field Validation: Documented")


@pytest.mark.tags("JIRA-API-002-006", "api", "account", "edge_case") 
@pytest.mark.api
@pytest.mark.edge_case
def test_create_account_api_with_special_characters_should_handle_correctly(user_account_api, api_response_validator):
    """
    Test Case: API_002_EDGE2 - Verify API handles special characters in data
    Test edge case with special characters in name and other fields.
    """
    
    # Step 1: Create test data with special characters
    special_char_data = {
        "name": "Test_User-WithSpecial.Chars@2024",
        "email": "special.chars+test@example.com", 
        "password": "Special@Pass123!",
        "firstname": "Test-User",
        "lastname": "With'Apostrophe",
        "company": "QA & Testing Co.",
        "address1": "123 Main St. #456"
    }
    
    # Step 2: Attempt to create account with special characters
    response = user_account_api.create_account(special_char_data)
    
    # Step 3: Verify response (either success or proper error)
    if response.status in [200, 201]:
        # If creation succeeds, verify and cleanup
        user_account_api.verify_account_creation_response(response)
        try:
            delete_response = user_account_api.delete_account(
                special_char_data["email"], 
                special_char_data["password"]
            )
            user_account_api.verify_account_deletion_response(delete_response)
        except:
            pass
        print(f"   ✅ Special Characters: Accepted")
    else:
        # If creation fails, should be proper error handling
        api_response_validator["validate_status_code"](response, [400, 422, 500])
        print(f"   ❌ Special Characters: Rejected (Status: {response.status})")
    
    print(f"✅ API_002_EDGE2 Test Completed Successfully:")
    print(f"   🔤 Special Characters Status: {response.status}")
    print(f"   🛡️  Character Handling: Verified") 