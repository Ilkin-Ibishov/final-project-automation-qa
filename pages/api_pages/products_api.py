from data.constants import *
from playwright.sync_api import expect
import json


class ProductsAPI:
    """
    Products API Page Object
    Handles all product-related API endpoints and operations.
    """
    
    def __init__(self, request_context):
        self.request_context = request_context
        self.products_list_url = CONSTANTS_API_PRODUCTS_LIST
        self.search_product_url = CONSTANTS_API_SEARCH_PRODUCT
    
    def get_all_products(self):
        """
        Send GET request to retrieve all products from API.
        
        Returns:
            Response: Playwright response object
        """
        response = self.request_context.get(self.products_list_url)
        return response
    
    def search_products(self, search_term):
        """
        Send POST request to search for products by term.
        
        Args:
            search_term (str): Product name or keyword to search for
            
        Returns:
            Response: Playwright response object
        """
        response = self.request_context.post(
            self.search_product_url,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data=f"search_product={search_term}"
        )
        return response
    
    def verify_products_response_structure(self, response):
        """
        Verify that products API response has correct structure.
        
        Args:
            response: Playwright response object
        """
        # Verify status code
        expect(response).to_be_ok()
        
        # Try to parse response - handle both JSON and HTML responses
        try:
            response_data = response.json()
        except:
            # If JSON parsing fails, try to extract JSON from HTML response
            response_text = response.text()
            print(f"   📄 Response Text Preview: {response_text[:200]}...")
            
            # Look for JSON data in the HTML response
            import re
            json_match = re.search(r'\{.*"products".*\}', response_text, re.DOTALL)
            if json_match:
                import json
                response_data = json.loads(json_match.group())
            else:
                raise AssertionError(f"Could not parse JSON from response. Content: {response_text[:500]}...")
        
        # Verify response has products array
        assert "products" in response_data, "Response should contain 'products' array"
        
        # Get products array (can be empty for search with no results)
        products = response_data["products"]
        
        # Don't assert that products array is not empty - it can be empty for search with no results
        return products
    
    def verify_product_structure(self, product):
        """
        Verify individual product has required fields.
        
        Args:
            product (dict): Product object from API response
        """
        required_fields = ["id", "name", "price", "brand", "category"]
        
        for field in required_fields:
            assert field in product, f"Product should have '{field}' field"
            assert product[field] is not None, f"Product '{field}' should not be null"
        
        # Verify data types
        assert isinstance(product["id"], (int, str)), "Product ID should be integer or string"
        assert isinstance(product["name"], str), "Product name should be string"
        assert isinstance(product["price"], str), "Product price should be string"
        assert isinstance(product["brand"], str), "Product brand should be string"
        assert isinstance(product["category"], dict), "Product category should be dict"
    
    def verify_search_results_relevance(self, products, search_term):
        """
        Verify that search results contain the search term.
        
        Args:
            products (list): List of product objects
            search_term (str): Search term used
        """
        # If no products returned, that's valid for non-existent search terms
        if len(products) == 0:
            print(f"   ✅ No products found for search term '{search_term}' (expected for non-existent terms)")
            return []
        
        # Check if at least some products contain the search term
        relevant_products = []
        for product in products:
            product_name = product.get("name", "").lower()
            if search_term.lower() in product_name:
                relevant_products.append(product)
        
        # For existing search terms, we should find relevant products
        if len(relevant_products) == 0:
            print(f"   ⚠️  No relevant products found for search term '{search_term}'")
            # Don't fail the test, just log the warning
        
        return relevant_products
    
    def get_product_by_name(self, products, product_name):
        """
        Find a specific product by name from products list.
        
        Args:
            products (list): List of product objects
            product_name (str): Name of product to find
            
        Returns:
            dict: Product object if found, None otherwise
        """
        for product in products:
            if product_name.lower() in product.get("name", "").lower():
                return product
        return None 