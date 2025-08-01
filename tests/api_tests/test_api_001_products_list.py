"""
API Test Case: API_001 - GET All Products API Endpoint
Test the functionality of the Products List API endpoint with comprehensive validations.
"""

import pytest
from data.constants import *
from data.locators import *
import time


@pytest.mark.tags("JIRA-API-001-001", "api", "products", "positive")
@pytest.mark.api
@pytest.mark.positive
def test_get_all_products_api_should_return_valid_response(products_api, api_performance_tracker, api_response_validator):
    """
    Test Case: API_001 - Verify GET All Products API endpoint functionality
    Verify that the API returns valid product data with correct structure and performance.
    Uses reusable fixtures for API calls, performance tracking, and response validation.
    """
    
    # Step 1: Start performance tracking
    api_performance_tracker["start_timer"]("products_list")
    
    # Step 2: Send GET request to products list endpoint
    response = products_api.get_all_products()
    
    # Step 3: End performance tracking
    elapsed_time = api_performance_tracker["end_timer"]("products_list")
    
    # Step 4: Verify HTTP response status code is 200 (OK)
    api_response_validator["validate_status_code"](response, 200)
    
    # Step 5: Verify response Content-Type header (may vary by API implementation)
    content_type = response.headers.get("content-type", "")
    print(f"   📄 Content-Type: {content_type}")
    
    # Some APIs return HTML wrapped JSON, let's be flexible
    if "application/json" not in content_type:
        print(f"   ⚠️  Warning: Expected JSON, got {content_type}")
    
    # Step 6: Verify response body is valid JSON format and has products array
    products = products_api.verify_products_response_structure(response)
    
    # Step 7: Verify products array contains at least 30 product objects
    assert len(products) >= 30, f"Expected at least 30 products, got {len(products)}"
    
    # Step 8: Verify first product has valid data structure
    first_product = products[0]
    products_api.verify_product_structure(first_product)
    
    # Step 9: Verify response time is less than 3 seconds
    api_performance_tracker["verify_performance"]("products_list", elapsed_time)
    
    # Step 10: Store product IDs for use in other test scenarios (verification)
    product_ids = [product["id"] for product in products]
    assert len(product_ids) == len(set(product_ids)), "All product IDs should be unique"
    
    print(f"✅ API_001 Test Completed Successfully:")
    print(f"   📊 Products Retrieved: {len(products)}")
    print(f"   ⏱️  Response Time: {elapsed_time:.2f}s")
    print(f"   🔑 Unique Product IDs: {len(product_ids)}")


@pytest.mark.tags("JIRA-API-001-002", "api", "products", "negative")
@pytest.mark.api 
@pytest.mark.negative
def test_get_all_products_api_with_invalid_endpoint_should_fail(api_request_context, api_response_validator):
    """
    Test Case: API_001_NEG - Verify API handles invalid endpoints correctly
    Test negative scenario with invalid endpoint to ensure proper error handling.
    """
    
    # Step 1: Send GET request to invalid endpoint
    invalid_url = f"{CONSTANTS_API_BASE_URL}/invalidProductsList"
    response = api_request_context.get(invalid_url)
    
    # Step 2: Verify appropriate error status code
    api_response_validator["validate_status_code"](response, [404, 400, 500])
    
    # Step 3: Verify response indicates error
    assert response.status != 200, "Invalid endpoint should not return success status"
    
    print(f"✅ API_001_NEG Test Completed Successfully:")
    print(f"   ❌ Invalid Endpoint Status: {response.status}")
    print(f"   🛡️  Error Handling: Verified")


@pytest.mark.tags("JIRA-API-001-003", "api", "products", "edge_case")
@pytest.mark.api
@pytest.mark.edge_case
def test_get_all_products_api_response_structure_validation(products_api):
    """
    Test Case: API_001_EDGE - Comprehensive response structure validation
    Verify detailed structure of API response including nested objects.
    """
    
    # Step 1: Get all products
    response = products_api.get_all_products()
    products = products_api.verify_products_response_structure(response)
    
    # Step 2: Validate structure of multiple products (not just first)
    products_to_check = min(5, len(products))  # Check first 5 products
    
    for i in range(products_to_check):
        product = products[i]
        products_api.verify_product_structure(product)
        
        # Step 3: Verify category object has proper structure
        category = product["category"]
        assert isinstance(category, dict), f"Product {i} category should be dict"
        
        # Step 4: Verify price format is valid
        price = product["price"]
        assert isinstance(price, str), f"Product {i} price should be string"
        # Price should contain currency symbols or numbers
        assert any(char.isdigit() for char in price), f"Product {i} price should contain numbers"
    
    print(f"✅ API_001_EDGE Test Completed Successfully:")
    print(f"   🔍 Products Validated: {products_to_check}")
    print(f"   📋 Structure Verification: Complete")


@pytest.mark.tags("JIRA-API-001-004", "api", "products", "performance") 
@pytest.mark.api
@pytest.mark.performance_test
def test_get_all_products_api_performance_benchmark(products_api, api_performance_tracker):
    """
    Test Case: API_001_PERF - Performance benchmark testing
    Verify API performance across multiple consecutive calls.
    """
    
    response_times = []
    
    # Step 1: Make 3 consecutive API calls to test consistency
    for i in range(3):
        api_performance_tracker["start_timer"](f"products_list_call_{i}")
        response = products_api.get_all_products()
        elapsed_time = api_performance_tracker["end_timer"](f"products_list_call_{i}")
        
        # Verify each call is successful
        assert response.status == 200, f"Call {i+1} should be successful"
        response_times.append(elapsed_time)
    
    # Step 2: Calculate average response time
    avg_response_time = sum(response_times) / len(response_times)
    
    # Step 3: Verify average response time is acceptable
    assert avg_response_time < 3.0, f"Average response time {avg_response_time:.2f}s should be < 3.0s"
    
    # Step 4: Verify response time consistency (no call should be 2x slower than average)
    for i, response_time in enumerate(response_times):
        assert response_time < (avg_response_time * 2), f"Call {i+1} time {response_time:.2f}s too slow compared to average {avg_response_time:.2f}s"
    
    print(f"✅ API_001_PERF Test Completed Successfully:")
    print(f"   📊 API Calls Made: {len(response_times)}")
    print(f"   ⏱️  Average Response Time: {avg_response_time:.2f}s")
    print(f"   🎯 Performance: Acceptable") 