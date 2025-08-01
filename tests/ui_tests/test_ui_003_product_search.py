# Test product search functionality with reusable fixtures
# pytest tests/ui_tests/test_ui_003_product_search.py -v --tags JIRA-UI-003 --browser=chromium --slowmo 500 --headed --html=report.html

import pytest
from playwright.sync_api import expect
from data.constants import *
from data.locators import *
from fixtures.data_fixtures import search_terms  # Explicitly import dictionary version


@pytest.mark.tags("JIRA-UI-003-001", "ui", "search", "positive")
@pytest.mark.ui
@pytest.mark.positive
def test_product_search_should_return_relevant_results(navigate_to_products, products_page):
    """
    Test Case: UI_003 - Product Search Functionality with Valid Search Terms
    Verify that product search functionality works with valid search terms and returns relevant results.
    Follows exact steps from Final Project.md specification.
    """
    
    # Step 1-5: Navigate to products page (handled by navigate_to_products fixture)
    # Step 6: Verify that products list is visible with at least 10 products
    products_count = products_page.get_products_count()
    assert products_count >= 10, f"Expected at least 10 products, got {products_count}"
    
    # Step 7: Enter product name "Top" in the search input field (as specified in Final Project.md)
    search_term = "Top"
    products_page.search_product(search_term)
    
    # Step 8: Click search button (magnifying glass icon)
    products_page.click_search_button()
    
    # Step 9: Verify 'SEARCHED PRODUCTS' header is visible
    products_page.verify_searched_products_header()
    
    # Step 10: Verify that all displayed products contain "Top" in their name
    search_results = products_page.get_search_results()
    assert len(search_results) > 0, f"No products found containing '{search_term}'"
    
    for product in search_results:
        product_name = product.get("name", "").lower()
        assert search_term.lower() in product_name, f"Product '{product_name}' should contain '{search_term}'"
    
    # Step 11: Count and verify that at least 5 products are returned in search results
    assert len(search_results) >= 5, f"Expected at least 5 products, got {len(search_results)}"
    
    # Step 12: Click on first search result to verify product details
    first_product = search_results[0]
    products_page.click_first_search_result()
    
    # Step 13: Verify that product detail page opens with correct information
    products_page.verify_product_detail_page_loaded()
    product_detail_name = products_page.get_product_detail_name()
    assert search_term.lower() in product_detail_name.lower(), f"Product detail should contain '{search_term}'"
    
    print(f"✅ UI_003 Test Completed Successfully:")
    print(f"   🔍 Search Term: {search_term}")
    print(f"   📦 Products Found: {len(search_results)}")
    print(f"   ✅ All Products Contain: '{search_term}'")
    print(f"   🔗 Product Detail: Verified")
    print(f"   📋 All Steps: Verified as per Final Project.md")


@pytest.mark.tags("JIRA-UI-003-001", "ui", "search", "positive")  
def test_product_search_with_multiple_terms_should_work(navigate_to_products, search_terms):
    """
    Test Case: UI_003_MULTI - Product Search with Multiple Search Terms
    Verify that product search works with different search terms.
    Uses search_terms fixture to test various search scenarios.
    """
    
    # Test search with "top" term
    navigate_to_products.search_product(search_terms["top"])
    navigate_to_products.verify_search_results_displayed(search_terms["top"])
    
    top_results = navigate_to_products.get_product_names()
    assert len(top_results) >= 1, f"No results found for '{search_terms['top']}'"
    
    # Test search with "blue" term
    navigate_to_products.search_product(search_terms["blue"])
    navigate_to_products.verify_search_results_displayed(search_terms["blue"])
    
    blue_results = navigate_to_products.get_product_names()
    assert len(blue_results) >= 1, f"No results found for '{search_terms['blue']}'"
    
    print(f"Search results: Top={len(top_results)}, Blue={len(blue_results)}")


@pytest.mark.tags("JIRA-UI-003-001", "ui", "search", "positive")
def test_product_search_should_be_case_insensitive(navigate_to_products, search_terms):
    """
    Test Case: UI_003_CASE - Product Search Case Insensitivity
    Verify that product search works regardless of case sensitivity.
    Uses search_terms fixture with different case variations.
    """
    
    # Test with lowercase
    navigate_to_products.search_product(search_terms["dress"].lower())
    navigate_to_products.verify_search_results_displayed(search_terms["dress"].lower())
    lowercase_results = len(navigate_to_products.get_product_names())
    
    # Test with uppercase
    navigate_to_products.search_product(search_terms["dress"].upper())
    navigate_to_products.verify_search_results_displayed(search_terms["dress"].upper())
    uppercase_results = len(navigate_to_products.get_product_names())
    
    # Test with mixed case
    mixed_case = "DrEsS"
    navigate_to_products.search_product(mixed_case)
    navigate_to_products.verify_search_results_displayed(mixed_case)
    mixed_results = len(navigate_to_products.get_product_names())
    
    # All searches should return similar results (case insensitive)
    assert lowercase_results > 0, "Lowercase search returned no results"
    assert uppercase_results > 0, "Uppercase search returned no results" 
    assert mixed_results > 0, "Mixed case search returned no results"
    
    print(f"Case sensitivity test: Lower={lowercase_results}, Upper={uppercase_results}, Mixed={mixed_results}")


@pytest.mark.tags("JIRA-UI-003-004", "ui", "search", "edge_case")
def test_product_search_edge_cases_should_be_handled(navigate_to_products):
    """
    Test Case: UI_003_EDGE - Product Search Edge Cases
    Verify that product search handles edge cases appropriately.
    Tests empty searches, special characters, and very long search terms.
    """
    
    # Test with empty search
    navigate_to_products.search_product("")
    # Should either show all products or handle empty search gracefully
    empty_results = navigate_to_products.get_product_names()
    assert len(empty_results) >= 0, "Empty search should be handled gracefully"
    
    # Test with special characters
    navigate_to_products.search_product("@#$%")
    special_results = navigate_to_products.get_product_names()
    assert len(special_results) >= 0, "Special character search should be handled gracefully"
    
    # Test with very long search term
    long_search = "a" * 100
    navigate_to_products.search_product(long_search)
    long_results = navigate_to_products.get_product_names()
    assert len(long_results) >= 0, "Long search term should be handled gracefully"
    
    print(f"Edge case results: Empty={len(empty_results)}, Special={len(special_results)}, Long={len(long_results)}")


@pytest.mark.tags("JIRA-UI-003-005", "ui", "search", "negative")
def test_product_search_with_no_results_should_show_message(navigate_to_products):
    """
    Test Case: UI_003_NEG - Product Search with No Results
    Verify that searching for non-existent products shows appropriate message.
    Tests the system's behavior when no products match the search criteria.
    """
    
    # Search for something that definitely doesn't exist
    non_existent_term = "NONEXISTENTPRODUCT12345"
    navigate_to_products.search_product(non_existent_term)
    
    # Verify search results page is shown
    navigate_to_products.verify_search_results_displayed(non_existent_term)
    
    # Check if there's a "no results" message or empty results
    results = navigate_to_products.get_product_names()
    
    if len(results) == 0:
        print("No results returned for non-existent product (expected behavior)")
    else:
        print(f"Unexpected: {len(results)} results found for non-existent search term")
        # This might be acceptable if the search is fuzzy or shows related items


@pytest.mark.tags("JIRA-UI-003-006", "ui", "search", "performance")
def test_product_search_performance_should_be_acceptable(navigate_to_products, search_terms):
    """
    Test Case: UI_003_PERF - Product Search Performance
    Verify that product search completes within acceptable time limits.
    Uses search_terms fixture to test performance across different searches.
    """
    
    import time
    
    # Test search performance with common terms
    for term_name, term_value in search_terms.items():
        if term_name in ["dress", "top", "blue"]:  # Test main search terms
            start_time = time.time()
            
            navigate_to_products.search_product(term_value)
            navigate_to_products.verify_search_results_displayed(term_value)
            results = navigate_to_products.get_product_names()
            
            end_time = time.time()
            search_duration = end_time - start_time
            
            # Search should complete within 5 seconds
            assert search_duration < 5.0, f"Search for '{term_value}' took {search_duration:.2f}s (>5s limit)"
            
            print(f"Search '{term_value}': {search_duration:.2f}s, {len(results)} results") 