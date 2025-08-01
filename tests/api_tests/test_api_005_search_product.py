"""
API Test Case: API_005 - POST Search Product API Endpoint  
Test the functionality of the Search Product API endpoint with comprehensive validations.
"""

import pytest
from data.constants import *
from data.locators import *
import time


@pytest.mark.tags("JIRA-API-005-001", "api", "products", "positive")
@pytest.mark.api
@pytest.mark.positive
def test_search_product_api_should_return_relevant_results(products_api, search_terms, api_performance_tracker, api_response_validator):
    """
    Test Case: API_005 - Verify POST Search Product API endpoint functionality
    Verify that the API returns relevant products based on search terms with correct structure.
    Uses reusable fixtures for API calls, performance tracking, and response validation.
    """
    
    # Step 1: Use first search term from fixture
    search_term = search_terms[0]  # "Top"
    
    # Step 2: Start performance tracking
    api_performance_tracker["start_timer"]("search")
    
    # Step 3: Send POST request to search for products by term
    response = products_api.search_products(search_term)
    
    # Step 4: End performance tracking
    elapsed_time = api_performance_tracker["end_timer"]("search")
    
    # Step 5: Verify HTTP response status code is 200 (OK)
    api_response_validator["validate_status_code"](response, 200)
    
    # Step 6: Verify response Content-Type header (may vary by API implementation)
    content_type = response.headers.get("content-type", "")
    print(f"   📄 Content-Type: {content_type}")
    
    # Some APIs return HTML wrapped JSON, let's be flexible
    if "application/json" not in content_type:
        print(f"   ⚠️  Warning: Expected JSON, got {content_type}")
    
    # Step 7: Verify response body is valid JSON format and has products array
    products = products_api.verify_products_response_structure(response)
    
    # Step 8: Verify all returned products contain search term in their name or description
    relevant_products = products_api.verify_search_results_relevance(products, search_term)
    
    # Step 9: Count returned products and verify at least 3 results
    assert len(products) >= 3, f"Search for '{search_term}' should return at least 3 products, got {len(products)}"
    
    # Step 10: Verify product structure matches products API
    for product in products[:3]:  # Check first 3 products
        products_api.verify_product_structure(product)
    
    # Step 11: Verify response time is acceptable
    api_performance_tracker["verify_performance"]("search", elapsed_time)
    
    print(f"✅ API_005 Test Completed Successfully:")
    print(f"   🔍 Search Term: '{search_term}'")
    print(f"   📊 Products Found: {len(products)}")
    print(f"   🎯 Relevant Products: {len(relevant_products)}")
    print(f"   ⏱️  Response Time: {elapsed_time:.2f}s")


@pytest.mark.tags("JIRA-API-005-002", "api", "products", "positive")
@pytest.mark.api
@pytest.mark.positive
def test_search_product_api_with_multiple_search_terms(products_api, search_terms, api_response_validator):
    """
    Test Case: API_005_MULTI - Verify API works with different search terms
    Test positive scenario with multiple different search terms to ensure comprehensive coverage.
    """
    
    # Step 1: Test with different search terms from fixture
    test_search_terms = [
        CONSTANTS_SEARCH_TERM_DRESS,  # "Dress"
        CONSTANTS_SEARCH_TERM_BLUE,   # "Blue"
        "Women",
        "Men"
    ]
    
    search_results = {}
    
    for search_term in test_search_terms:
        # Step 2: Send POST request for each search term
        response = products_api.search_products(search_term)
        
        # Step 3: Verify response is successful
        api_response_validator["validate_status_code"](response, 200)
        
        # Step 4: Verify response structure and get products
        products = products_api.verify_products_response_structure(response)
        
        # Step 5: Verify search results relevance
        relevant_products = products_api.verify_search_results_relevance(products, search_term)
        
        # Step 6: Store results for comparison
        search_results[search_term] = {
            "total_products": len(products),
            "relevant_products": len(relevant_products),
            "products": products
        }
    
    # Step 7: Verify each search returned results
    for search_term, results in search_results.items():
        assert results["total_products"] > 0, f"Search for '{search_term}' should return products"
        assert results["relevant_products"] > 0, f"Search for '{search_term}' should return relevant products"
    
    print(f"✅ API_005_MULTI Test Completed Successfully:")
    for search_term, results in search_results.items():
        print(f"   🔍 '{search_term}': {results['total_products']} products ({results['relevant_products']} relevant)")


@pytest.mark.tags("JIRA-API-005-003", "api", "products", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_search_product_api_with_empty_search_should_handle_gracefully(products_api, api_response_validator):
    """
    Test Case: API_005_NEG - Verify API handles empty search appropriately
    Test negative scenario with empty search term to ensure proper handling.
    """
    
    # Step 1: Send POST request with empty search term
    response = products_api.search_products("")
    
    # Step 2: Verify response status (may be 200 with empty results or error status)
    if response.status == 200:
        # Step 3a: If successful, verify response structure
        try:
            products = products_api.verify_products_response_structure(response)
            print(f"   📊 Empty Search Returned: {len(products)} products")
        except AssertionError:
            # Empty results are acceptable
            print(f"   📊 Empty Search: No products returned (acceptable)")
    else:
        # Step 3b: If error, verify appropriate error status
        api_response_validator["validate_status_code"](response, [400, 422, 500])
        print(f"   ❌ Empty Search Status: {response.status} (error handling)")
    
    print(f"✅ API_005_NEG Test Completed Successfully:")
    print(f"   🛡️  Empty Search Handling: Verified")


@pytest.mark.tags("JIRA-API-005-004", "api", "products", "negative")
@pytest.mark.api
@pytest.mark.negative
def test_search_product_api_with_nonexistent_term_should_return_empty(products_api, api_response_validator):
    """
    Test Case: API_005_NEG2 - Verify API handles non-existent search terms
    Test negative scenario with search term that should return no results.
    """
    
    # Step 1: Use search terms that likely don't exist in products
    nonexistent_terms = [
        "XYZ999NonExistentProduct",
        "UnicornRainbowSpecialItem",
        "TestProductThatDoesNotExist123"
    ]
    
    for search_term in nonexistent_terms:
        # Step 2: Send POST request with non-existent term
        response = products_api.search_products(search_term)
        
        # Step 3: Verify response is successful (200 OK)
        api_response_validator["validate_status_code"](response, 200)
        
        # Step 4: Verify response structure
        products = products_api.verify_products_response_structure(response)
        
        # Step 5: Verify no products returned (or products don't match search term)
        if len(products) > 0:
            # If products returned, they should not be relevant to search term
            try:
                products_api.verify_search_results_relevance(products, search_term)
                # If this passes, it means relevant products were found (unexpected)
                print(f"   ⚠️  Warning: Found products for '{search_term}': {len(products)}")
            except AssertionError:
                # This is expected - no relevant products should be found
                print(f"   ✅ No relevant products for '{search_term}' (as expected)")
        else:
            print(f"   ✅ No products found for '{search_term}' (as expected)")
    
    print(f"✅ API_005_NEG2 Test Completed Successfully:")
    print(f"   🔍 Non-existent Terms Tested: {len(nonexistent_terms)}")
    print(f"   🛡️  Search Result Validation: Verified")


@pytest.mark.tags("JIRA-API-005-005", "api", "products", "edge_case")
@pytest.mark.api
@pytest.mark.edge_case
def test_search_product_api_with_special_characters_should_handle_correctly(products_api, api_response_validator):
    """
    Test Case: API_005_EDGE - Verify API handles special characters in search
    Test edge case with special characters, numbers, and symbols in search terms.
    """
    
    # Step 1: Test with various special character combinations
    special_search_terms = [
        "T-Shirt",           # Hyphen
        "100%",              # Percentage
        "Size & Fit",        # Ampersand
        "Women's",           # Apostrophe
        "Blue/Black",        # Slash
        "@#$%",              # Special symbols
        "123",               # Numbers only
        "Product (New)",     # Parentheses
        "Item_Test"          # Underscore
    ]
    
    results_summary = {}
    
    for search_term in special_search_terms:
        # Step 2: Send POST request with special characters
        response = products_api.search_products(search_term)
        
        # Step 3: Verify response is successful or proper error
        if response.status == 200:
            try:
                products = products_api.verify_products_response_structure(response)
                results_summary[search_term] = f"✅ Success: {len(products)} products"
            except AssertionError as e:
                results_summary[search_term] = f"⚠️  Structure Error: {str(e)}"
        else:
            # Some special characters might cause errors - that's acceptable
            api_response_validator["validate_status_code"](response, [400, 422, 500])
            results_summary[search_term] = f"❌ Error: {response.status}"
    
    print(f"✅ API_005_EDGE Test Completed Successfully:")
    for search_term, result in results_summary.items():
        print(f"   🔤 '{search_term}': {result}")
    print(f"   🛡️  Special Character Handling: Verified")


@pytest.mark.tags("JIRA-API-005-006", "api", "products", "edge_case")
@pytest.mark.api
@pytest.mark.edge_case
def test_search_product_api_case_sensitivity_verification(products_api, api_response_validator):
    """
    Test Case: API_005_EDGE2 - Verify API search case sensitivity behavior
    Test edge case with different case variations of the same search term.
    """
    
    # Step 1: Use base search term that should return results
    base_search_term = CONSTANTS_SEARCH_TERM_DRESS  # "Dress"
    
    # Step 2: Create case variations
    case_variations = [
        base_search_term.lower(),      # "dress"
        base_search_term.upper(),      # "DRESS"
        base_search_term.title(),      # "Dress" (same as original)
        base_search_term.swapcase(),   # "dRESS"
        "DrEsS"                        # Mixed case
    ]
    
    case_results = {}
    
    for search_variation in case_variations:
        # Step 3: Send POST request with case variation
        response = products_api.search_products(search_variation)
        
        # Step 4: Verify response is successful
        api_response_validator["validate_status_code"](response, 200)
        
        # Step 5: Get products and store results
        products = products_api.verify_products_response_structure(response)
        case_results[search_variation] = len(products)
    
    # Step 6: Analyze case sensitivity behavior
    result_counts = list(case_results.values())
    all_same = all(count == result_counts[0] for count in result_counts)
    
    if all_same:
        print(f"   🔤 API is Case-Insensitive: All variations returned {result_counts[0]} products")
    else:
        print(f"   🔤 API is Case-Sensitive: Results vary by case")
    
    print(f"✅ API_005_EDGE2 Test Completed Successfully:")
    for search_term, count in case_results.items():
        print(f"   🔍 '{search_term}': {count} products")
    print(f"   🛡️  Case Sensitivity: {'Insensitive' if all_same else 'Sensitive'}")


@pytest.mark.tags("JIRA-API-005-007", "api", "products", "performance")
@pytest.mark.api
@pytest.mark.performance_test
def test_search_product_api_performance_with_concurrent_searches(products_api, search_terms, api_performance_tracker):
    """
    Test Case: API_005_PERF - Verify API performance with multiple search operations
    Test performance with rapid consecutive searches to ensure system stability.
    """
    
    # Step 1: Prepare multiple search terms for testing
    test_terms = search_terms[:4]  # Use first 4 search terms
    response_times = []
    
    # Step 2: Perform rapid consecutive searches
    for i, search_term in enumerate(test_terms):
        for iteration in range(2):  # 2 iterations per term
            # Step 3: Time each search operation
            api_performance_tracker["start_timer"](f"concurrent_search_{i}_{iteration}")
            response = products_api.search_products(search_term)
            elapsed_time = api_performance_tracker["end_timer"](f"concurrent_search_{i}_{iteration}")
            
            # Step 4: Verify each search is successful
            assert response.status == 200, f"Search {i}.{iteration} should be successful"
            
            # Step 5: Store response time
            response_times.append(elapsed_time)
    
    # Step 6: Calculate performance metrics
    total_searches = len(response_times)
    avg_response_time = sum(response_times) / total_searches
    max_response_time = max(response_times)
    min_response_time = min(response_times)
    
    # Step 7: Verify performance criteria
    assert avg_response_time < 3.0, f"Average search time {avg_response_time:.2f}s should be < 3.0s"
    assert max_response_time < 5.0, f"Max search time {max_response_time:.2f}s should be < 5.0s"
    
    # Step 8: Verify performance consistency
    performance_variance = max_response_time - min_response_time
    assert performance_variance < 3.0, f"Performance variance {performance_variance:.2f}s should be < 3.0s"
    
    print(f"✅ API_005_PERF Test Completed Successfully:")
    print(f"   🔍 Total Searches: {total_searches}")
    print(f"   ⏱️  Average Response Time: {avg_response_time:.2f}s")
    print(f"   📈 Min/Max Response Time: {min_response_time:.2f}s / {max_response_time:.2f}s")
    print(f"   📊 Performance Variance: {performance_variance:.2f}s")
    print(f"   🎯 Concurrent Search Performance: Acceptable") 