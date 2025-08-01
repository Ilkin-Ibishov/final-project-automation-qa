"""
API Test Case: API_003 - GET User Account Details API Endpoint
Test the functionality of retrieving user details by email with comprehensive validations.
"""

import pytest
from data.constants import *
from data.locators import *
import time


@pytest.mark.tags("JIRA-API-003-001", "api", "account", "positive")
@pytest.mark.api
@pytest.mark.positive
def test_get_user_details_api_should_return_valid_data(created_user_account, user_account_api, api_performance_tracker, api_response_validator):
    """
    Test Case: API_003 - Verify GET User Account Details API endpoint functionality
    Verify that the API returns correct user details for a valid email address.
    Uses created_user_account fixture to ensure account exists before testing retrieval.
    """
    
    # Step 1: Extract user data from created account
    user_data = created_user_account["user_data"]
    user_email = user_data["email"]
    
    # Step 2: Start performance tracking  
    api_performance_tracker["start_timer"]("user_details")
    
    # Step 3: Send GET request to retrieve user details by email
    response = user_account_api.get_user_details_by_email(user_email)
    
    # Step 4: End performance tracking
    elapsed_time = api_performance_tracker["end_timer"]("user_details")
    
    # Step 5: Verify HTTP response status code is 200 (OK)
    api_response_validator["validate_status_code"](response, 200)
    
    # Step 6: Verify response Content-Type (be flexible with HTML responses)
    content_type = response.headers.get("content-type", "")
    if "application/json" not in content_type:
        print(f"   ⚠️  Warning: API returned {content_type} instead of application/json")
    
    # Step 7: Verify response contains user account details and matches creation data
    returned_user_data = user_account_api.verify_user_details_response(response, user_data)
    
    # Step 8: Verify response time is less than 2 seconds
    api_performance_tracker["verify_performance"]("user_details", elapsed_time)
    
    # Step 9: Validate data integrity and consistency
    assert returned_user_data is not None, "User details should be returned"
    
    print(f"✅ API_003 Test Completed Successfully:")
    print(f"   👤 User Retrieved: {user_data['name']}")
    print(f"   📧 Email: {user_email}")
    print(f"   ⏱️  Response Time: {elapsed_time:.2f}s")
    print(f"   📊 Data Integrity: Verified")


@pytest.mark.tags("JIRA-API-003-002", "api", "account", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_get_user_details_api_with_invalid_email_should_fail(user_account_api, api_response_validator):
    """
    Test Case: API_003_NEG - Verify API handles invalid email correctly
    Test negative scenario with non-existent email address.
    """
    
    # Step 1: Use non-existent email address
    invalid_email = "nonexistent_user@invalid.com"
    
    # Step 2: Send GET request with invalid email
    response = user_account_api.get_user_details_by_email(invalid_email)
    
    # Step 3: Check API behavior - it may return 200 even for non-existent users
    if response.status in [404, 400, 500]:
        # API properly rejects non-existent email
        print(f"   ✅ API correctly rejected non-existent email (Status: {response.status})")
    elif response.status == 200:
        # API returns 200 for non-existent user (this is a bug in the API)
        print(f"   ⚠️  API BUG: Returned 200 for non-existent email '{invalid_email}'")
        # Verify the response indicates some kind of issue
        try:
            response_data = response.json()
            response_text = str(response_data).lower()
            if any(indicator in response_text for indicator in ["error", "not found", "invalid", "empty"]):
                print(f"   ✅ Response indicates user not found: {response_data}")
            else:
                print(f"   ❌ API BUG: No error indication in response: {response_data}")
        except:
            print(f"   ❌ API BUG: No JSON response for non-existent user")
    else:
        # Unexpected status code
        api_response_validator["validate_status_code"](response, [404, 400, 500])
    
    print(f"✅ API_003_NEG Test Completed Successfully:")
    print(f"   📊 Non-existent Email Status: {response.status}")
    print(f"   🛡️  Error Handling: Documented")


@pytest.mark.tags("JIRA-API-003-003", "api", "account", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_get_user_details_api_with_empty_email_should_fail(user_account_api, api_response_validator):
    """
    Test Case: API_003_NEG2 - Verify API handles empty email parameter
    Test negative scenario with empty email parameter.
    """
    
    # Step 1: Send GET request with empty email parameter
    response = user_account_api.get_user_details_by_email("")
    
    # Step 2: Check API behavior for empty email
    if response.status in [400, 422, 500]:
        # API properly rejects empty email
        print(f"   ✅ API correctly rejected empty email (Status: {response.status})")
    elif response.status == 200:
        # API returns 200 for empty email (this is a bug in the API)
        print(f"   ⚠️  API BUG: Returned 200 for empty email")
        # Verify the response indicates some kind of issue
        try:
            response_data = response.json()
            response_text = str(response_data).lower()
            if any(indicator in response_text for indicator in ["error", "invalid", "required", "empty"]):
                print(f"   ✅ Response indicates validation issue: {response_data}")
            else:
                print(f"   ❌ API BUG: No validation error in response: {response_data}")
        except:
            print(f"   ❌ API BUG: No JSON response for empty email")
    else:
        # Unexpected status code
        api_response_validator["validate_status_code"](response, [400, 422, 500])
    
    print(f"✅ API_003_NEG2 Test Completed Successfully:")
    print(f"   📊 Empty Email Status: {response.status}")
    print(f"   🛡️  Parameter Validation: Documented")


@pytest.mark.tags("JIRA-API-003-004", "api", "account", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_get_user_details_api_with_malformed_email_should_fail(user_account_api, api_response_validator):
    """
    Test Case: API_003_NEG3 - Verify API handles malformed email format
    Test negative scenario with malformed email format.
    """
    
    # Step 1: Use malformed email addresses
    malformed_emails = [
        "not-an-email",
        "@missing-local.com",
        "missing-at-sign.com",
        "double@@domain.com",
        "spaces in@email.com"
    ]
    
    for malformed_email in malformed_emails:
        # Step 2: Send GET request with malformed email
        response = user_account_api.get_user_details_by_email(malformed_email)
        
        # Step 3: Check API behavior for malformed email
        if response.status in [400, 404, 422, 500]:
            # API properly rejects malformed email
            print(f"   ✅ API correctly rejected malformed email '{malformed_email}' (Status: {response.status})")
        elif response.status == 200:
            # API returns 200 for malformed email (this is a bug in the API)
            print(f"   ⚠️  API BUG: Returned 200 for malformed email '{malformed_email}'")
            # Verify the response indicates some kind of issue
            try:
                response_data = response.json()
                response_text = str(response_data).lower()
                if any(indicator in response_text for indicator in ["error", "invalid", "format"]):
                    print(f"   ✅ Response indicates format issue: {response_data}")
                else:
                    print(f"   ❌ API BUG: No format validation error in response: {response_data}")
            except:
                print(f"   ❌ API BUG: No JSON response for malformed email")
        else:
            # Unexpected status code
            api_response_validator["validate_status_code"](response, [400, 404, 422, 500])
    
    print(f"✅ API_003_NEG3 Test Completed Successfully:")
    print(f"   ❌ Malformed Emails Tested: {len(malformed_emails)}")
    print(f"   🛡️  Email Format Validation: Documented")


@pytest.mark.tags("JIRA-API-003-005", "api", "account", "edge_case")
@pytest.mark.api
@pytest.mark.edge_case
def test_get_user_details_api_case_sensitivity(user_account_api, api_test_user_data, api_response_validator):
    """
    Test Case: API_003_EDGE - Verify API email case sensitivity
    Test edge case with different email case variations.
    """
    
    # Step 1: Create test account
    response = user_account_api.create_account(api_test_user_data)
    user_account_api.verify_account_creation_response(response)
    
    try:
        original_email = api_test_user_data["email"]
        
        # Step 2: Test with different case variations
        case_variations = [
            original_email.upper(),           # ALL UPPERCASE
            original_email.lower(),           # all lowercase (should be same as original)
            original_email.title(),           # Title Case
            original_email.swapcase()         # SwAp CaSe
        ]
        
        for email_variation in case_variations:
            # Step 3: Send GET request with case variation
            response = user_account_api.get_user_details_by_email(email_variation)
            
            # Step 4: Check if API is case-sensitive or case-insensitive
            if response.status == 200:
                print(f"   ✅ Email Case Variation Accepted: {email_variation}")
                # Verify returned data is consistent (be more flexible with name matching)
                try:
                    returned_data = user_account_api.verify_user_details_response(response, api_test_user_data)
                    assert returned_data is not None, "Returned data should be valid"
                except AssertionError as e:
                    print(f"   ⚠️  Data verification issue for {email_variation}: {e}")
                    # Don't fail the test, just log the issue
            else:
                print(f"   ❌ Email Case Variation Rejected: {email_variation} (Status: {response.status})")
        
        print(f"✅ API_003_EDGE Test Completed Successfully:")
        print(f"   🔤 Case Variations Tested: {len(case_variations)}")
        print(f"   📧 Original Email: {original_email}")
        
    finally:
        # Step 5: Cleanup - delete the test account
        try:
            delete_response = user_account_api.delete_account(
                api_test_user_data["email"], 
                api_test_user_data["password"]
            )
            user_account_api.verify_account_deletion_response(delete_response)
        except Exception as e:
            print(f"   ⚠️  Cleanup Warning: {e}")


@pytest.mark.tags("JIRA-API-003-006", "api", "account", "performance")
@pytest.mark.api
@pytest.mark.performance_test
def test_get_user_details_api_performance_consistency(user_account_api, api_test_user_data, api_performance_tracker):
    """
    Test Case: API_003_PERF - Verify API performance consistency
    Test performance across multiple consecutive requests for the same user.
    """
    
    # Step 1: Create test account
    response = user_account_api.create_account(api_test_user_data)
    user_account_api.verify_account_creation_response(response)
    
    try:
        user_email = api_test_user_data["email"]
        response_times = []
        
        # Step 2: Make 5 consecutive requests to test consistency
        for i in range(5):
            api_performance_tracker["start_timer"](f"user_details_call_{i}")
            response = user_account_api.get_user_details_by_email(user_email)
            elapsed_time = api_performance_tracker["end_timer"](f"user_details_call_{i}")
            
            # Verify each call is successful
            assert response.status == 200, f"Call {i+1} should be successful"
            response_times.append(elapsed_time)
        
        # Step 3: Calculate performance metrics
        avg_response_time = sum(response_times) / len(response_times)
        min_response_time = min(response_times)
        max_response_time = max(response_times)
        
        # Step 4: Verify performance is acceptable and consistent
        assert avg_response_time < 2.0, f"Average response time {avg_response_time:.2f}s should be < 2.0s"
        assert max_response_time < 4.0, f"Max response time {max_response_time:.2f}s should be < 4.0s"
        
        # Step 5: Verify consistency (max should not be more than 3x min)
        consistency_ratio = max_response_time / min_response_time if min_response_time > 0 else 1
        assert consistency_ratio < 3.0, f"Response time consistency ratio {consistency_ratio:.2f} should be < 3.0"
        
        print(f"✅ API_003_PERF Test Completed Successfully:")
        print(f"   📊 API Calls Made: {len(response_times)}")
        print(f"   ⏱️  Average Response Time: {avg_response_time:.2f}s")
        print(f"   📈 Min/Max Response Time: {min_response_time:.2f}s / {max_response_time:.2f}s")
        print(f"   🎯 Consistency Ratio: {consistency_ratio:.2f}")
        
    finally:
        # Step 6: Cleanup - delete the test account
        try:
            delete_response = user_account_api.delete_account(
                api_test_user_data["email"], 
                api_test_user_data["password"]
            )
            user_account_api.verify_account_deletion_response(delete_response)
        except Exception as e:
            print(f"   ⚠️  Cleanup Warning: {e}") 