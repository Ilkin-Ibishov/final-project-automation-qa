# **QA Engineering Final Project \- Test Cases Documentation**

**Student Name:** Ilkin Ibishov

**Course:** Devhub Academy

**Project:** Final Project \- Task 1.1 (Test Case Design)

**Application Under Test:** [https://automationexercise.com](https://automationexercise.com)

**Submission Date:** 01.07.2025

## **Project Overview**

This document contains **15 comprehensive test scenarios** designed for the AutomationExercise.com e-commerce website, covering:

* **5 Web UI Test Scenarios** \- User interface testing  
* **5 API Test Scenarios** \- Backend API validation  
* **5 UI \+ API Combined Scenarios** \- Integration testing

All test scenarios are based on official test cases from [https://www.automationexercise.com/test\_cases](https://www.automationexercise.com/test_cases) and follow industry-standard documentation practices.

## **WEB UI TEST SCENARIOS**

### **Test Scenario ID: UI\_001**

**Test Scenario Description:** Verify user registration functionality with valid data and account cleanup

**Test Steps:**

1. Launch browser (Chrome/Firefox/Edge)  
2. Navigate to [https://automationexercise.com](https://automationexercise.com)  
3. Verify that home page is visible successfully  
4. Click on 'Signup / Login' button  
5. Verify 'New User Signup\!' text is visible  
6. Enter name: "TestUser\_" \+ current timestamp  
7. Enter unique email address: "testuser\_" \+ timestamp \+ "@example.com"  
8. Click 'Signup' button  
9. Verify that 'ENTER ACCOUNT INFORMATION' page is displayed  
10. Fill account information:  
    * Select Title: "Mr."  
    * Enter Password: "TestPassword123\!"  
    * Select Date of birth: Day: "15", Month: "January", Year: "1990"  
11. Select checkbox 'Sign up for our newsletter\!'  
12. Select checkbox 'Receive special offers from our partners\!'  
13. Fill address details:  
    * First name: "Test"  
    * Last name: "User"  
    * Company: "QA Test Company"  
    * Address: "123 Test Street"  
    * Address2: "Apartment 4B"  
    * Country: "United States"  
    * State: "California"  
    * City: "Los Angeles"  
    * Zipcode: "90210"  
    * Mobile Number: "1234567890"  
14. Click 'Create Account' button  
15. Verify that 'ACCOUNT CREATED\!' message is visible  
16. Click 'Continue' button  
17. Verify that 'Logged in as TestUser\_\[timestamp\]' is visible  
18. Click 'Delete Account' button  
19. Verify that 'ACCOUNT DELETED\!' message is visible and click 'Continue' button

**Expected Result:**

* User registration should complete successfully with all required fields  
* Account creation confirmation should be displayed  
* User should be automatically logged in after registration  
* Account deletion should work properly for cleanup  
* All navigation and form validations should function correctly

### **Test Scenario ID: UI\_002**

**Test Scenario Description:** Verify user login functionality with valid credentials

**Test Steps:**

1. Launch browser  
2. Navigate to [https://automationexercise.com](https://automationexercise.com)  
3. Verify that home page is visible successfully  
4. Click on 'Signup / Login' button  
5. Verify 'Login to your account' section is visible  
6. Enter correct email address: "testuser@automationexercise.com"  
7. Enter correct password: "password123"  
8. Click 'login' button  
9. Verify that 'Logged in as \[username\]' is visible in the header  
10. Verify user is redirected to the home page  
11. Click 'Logout' button to verify logout functionality  
12. Verify that user is navigated back to login page

**Expected Result:**

* Login form should accept valid credentials  
* User should be successfully logged in  
* User name should be displayed in the header after login  
* Logout functionality should work properly  
* Proper page redirections should occur

### **Test Scenario ID: UI\_003**

**Test Scenario Description:** Verify product search functionality with valid search terms

**Test Steps:**

1. Launch browser  
2. Navigate to [https://automationexercise.com](https://automationexercise.com)  
3. Verify that home page is visible successfully  
4. Click on 'Products' button in the navigation menu  
5. Verify user is navigated to 'ALL PRODUCTS' page successfully  
6. Verify that products list is visible with at least 10 products  
7. Enter product name "Top" in the search input field  
8. Click search button (magnifying glass icon)  
9. Verify 'SEARCHED PRODUCTS' header is visible  
10. Verify that all displayed products contain "Top" in their name  
11. Count and verify that at least 5 products are returned in search results  
12. Click on first search result to verify product details  
13. Verify that product detail page opens with correct information

**Expected Result:**

* Search functionality should work with partial text matches  
* Search results should only display relevant products  
* Search results header should be clearly visible  
* Product details should be accessible from search results  
* Search should be case-insensitive

### **Test Scenario ID: UI\_004**

**Test Scenario Description:** Verify add to cart functionality for multiple products

**Test Steps:**

1. Launch browser  
2. Navigate to [https://automationexercise.com](https://automationexercise.com)  
3. Verify that home page is visible successfully  
4. Click 'Products' button  
5. Hover over the first product in the product list  
6. Click 'Add to cart' button for the first product  
7. Click 'Continue Shopping' button in the modal  
8. Hover over the second product in the product list  
9. Click 'Add to cart' button for the second product  
10. Click 'View Cart' button in the modal  
11. Verify that cart page is displayed with URL containing '/view\_cart'  
12. Verify both products are present in the cart  
13. Verify product names, prices, and quantities are correct  
14. Verify that total price is calculated correctly  
15. Verify 'Proceed To Checkout' button is visible and clickable

**Expected Result:**

* Products should be successfully added to cart  
* Cart should maintain multiple products  
* All product information should display correctly in cart  
* Price calculations should be accurate  
* Cart functionality should be persistent during the session

### **Test Scenario ID: UI\_005**

**Test Scenario Description:** Verify contact form submission functionality with file upload

**Test Steps:**

1. Launch browser  
2. Navigate to [https://automationexercise.com](https://automationexercise.com)  
3. Verify that home page is visible successfully  
4. Click on 'Contact us' button in the navigation menu  
5. Verify 'GET IN TOUCH' header is visible on the contact page  
6. Fill out the contact form with the following details:  
   * Name: "Test User Contact"  
   * Email: "testcontact@example.com"  
   * Subject: "Test Subject \- Automation Testing"  
   * Message: "This is a test message for contact form validation. Testing file upload and form submission functionality."  
7. Upload a test file (create a small .txt file with test content)  
8. Click 'Submit' button  
9. Handle the alert dialog by clicking 'OK'  
10. Verify success message 'Success\! Your details have been submitted successfully.' is visible  
11. Click 'Home' button  
12. Verify that user is successfully redirected to the home page

**Expected Result:**

* Contact form should accept all valid inputs  
* File upload functionality should work properly  
* Form submission should show confirmation message  
* Navigation back to home page should work correctly  
* All form validations should function properly

## **API TEST SCENARIOS (5 Required)**

### **Test Scenario ID: API\_001**

**Test Scenario Description:** Verify GET All Products API endpoint functionality

**Test Steps:**

1. Send GET request to: [https://automationexercise.com/api/productsList](https://automationexercise.com/api/productsList)  
2. Verify HTTP response status code is 200 (OK)  
3. Verify response Content-Type header is 'application/json'  
4. Verify response body is valid JSON format  
5. Verify response contains 'products' array  
6. Verify products array contains at least 30 product objects  
7. For each product object, verify required fields are present:  
   * id (integer)  
   * name (string)  
   * price (string/number)  
   * brand (string)  
   * category (object with usertype and category)  
8. Verify first product has valid data structure  
9. Verify response time is less than 3 seconds  
10. Store product IDs for use in other test scenarios

**Expected Result:**

* API should return HTTP 200 status code  
* Response should contain properly structured product data  
* All products should have required fields with valid data types  
* Response should be performant (\< 3 seconds)  
* Product data should be consistent and usable for other operations

### **Test Scenario ID: API\_002**

**Test Scenario Description:** Verify POST Create Account API endpoint functionality

**Test Steps:**

1. Generate unique test data:  
   * name: "API\_Test\_User\_" \+ timestamp  
   * email: "apitest\_" \+ timestamp \+ "@example.com"  
   * password: "APIPassword123\!"  
2. Prepare POST request to: [https://automationexercise.com/api/createAccount](https://automationexercise.com/api/createAccount)  
3. Set request headers: 'Content-Type: application/x-www-form-urlencoded'  
4. Set request body parameters:  
   * name: \[generated name\]  
   * email: \[generated email\]  
   * password: \[generated password\]  
   * title: "Mr"  
   * birth\_date: "15"  
   * birth\_month: "1"  
   * birth\_year: "1990"  
   * firstname: "API"  
   * lastname: "TestUser"  
   * company: "QA Automation Company"  
   * address1: "123 API Test Street"  
   * country: "United States"  
   * zipcode: "12345"  
   * state: "California"  
   * city: "Los Angeles"  
   * mobile\_number: "9876543210"  
5. Send POST request  
6. Verify response status code is 201 (Created) or 200 (OK)  
7. Verify response contains success message  
8. Store created account details for cleanup

**Expected Result:**

* API should accept all required account creation parameters  
* Response should indicate successful account creation  
* Account should be created with provided details  
* Response should be properly formatted JSON  
* Created account should be accessible for further operations

### **Test Scenario ID: API\_003**

**Test Scenario Description:** Verify GET User Account Details API endpoint functionality

**Test Steps:**

1. Use account email from API\_002 test scenario  
2. Send GET request to: [https://automationexercise.com/api/getUserDetailByEmail](https://automationexercise.com/api/getUserDetailByEmail)  
3. Add request parameter: email=\[account\_email\_from\_API\_002\]  
4. Verify response status code is 200 (OK)  
5. Verify response Content-Type is 'application/json'  
6. Verify response contains user account details  
7. Validate returned user data matches account creation data:  
   * name field matches created account name  
   * email field matches created account email  
   * title field matches provided title  
   * birth\_date, birth\_month, birth\_year match provided values  
8. Verify response structure contains all expected fields  
9. Verify response time is less than 2 seconds  
10. Validate data integrity and consistency

**Expected Result:**

* API should return user details for valid email  
* Response should contain complete user information  
* Data should match the originally created account details  
* Response should be fast and reliable  
* All user fields should be properly populated

### **Test Scenario ID: API\_004**

**Test Scenario Description:** Verify DELETE User Account API endpoint functionality

**Test Steps:**

1. Use account details from API\_002 test scenario  
2. Send DELETE request to: [https://automationexercise.com/api/deleteAccount](https://automationexercise.com/api/deleteAccount)  
3. Set request parameters:  
   * email: \[account\_email\_from\_API\_002\]  
   * password: \[account\_password\_from\_API\_002\]  
4. Verify response status code is 200 (OK)  
5. Verify response contains success message indicating account deletion  
6. Attempt to GET user details with the same email (API\_003 scenario)  
7. Verify that subsequent GET request returns appropriate error/not found response  
8. Verify account no longer exists in the system  
9. Verify response format is consistent with other API responses  
10. Confirm cleanup is complete and no orphaned data remains

**Expected Result:**

* API should successfully delete account with valid credentials  
* Response should confirm successful account deletion  
* Deleted account should no longer be retrievable  
* System should properly clean up all associated account data  
* Error handling should work for non-existent accounts

### **Test Scenario ID: API\_005**

**Test Scenario Description:** Verify POST Search Product API endpoint functionality

**Test Steps:**

1. Send POST request to: [https://automationexercise.com/api/searchProduct](https://automationexercise.com/api/searchProduct)  
2. Set request headers: 'Content-Type: application/x-www-form-urlencoded'  
3. Set request body parameter: search\_product: "Top"  
4. Verify response status code is 200 (OK)  
5. Verify response Content-Type is 'application/json'  
6. Verify response contains 'products' array  
7. Verify all returned products contain "Top" in their name or description  
8. Count returned products and verify at least 3 results  
9. For each product in results, verify structure matches products API:  
   * id, name, price, brand, category fields present  
   * Data types are consistent with GET products API  
10. Test with different search terms: "Dress", "Blue", "Women"  
11. Verify empty search returns appropriate response  
12. Verify special characters in search are handled properly

**Expected Result:**

* Search API should return relevant products based on search term  
* Results should only contain products matching the search criteria  
* Response structure should be consistent with other product APIs  
* Different search terms should return appropriate results  
* Edge cases (empty search, special characters) should be handled gracefully

## **UI \+ API COMBINED TEST SCENARIOS (5 Required)**

### **Test Scenario ID: COMBINED\_001**

**Test Scenario Description:** Verify search products functionality and cart persistence after login (UI \+ API validation)

**Test Steps:**

1. **API Step:** Send POST request to search for "Dress" products via API  
   * Endpoint: [https://automationexercise.com/api/searchProduct](https://automationexercise.com/api/searchProduct)  
   * Parameter: search\_product: "Dress"  
   * Store API response product details and count  
2. **UI Step:** Open browser and navigate to [https://automationexercise.com](https://automationexercise.com)  
3. **UI Step:** Click on 'Products' button  
4. **UI Step:** Enter "Dress" in search input and click search button  
5. **UI Step:** Count displayed search results and compare with API response  
6. **UI Step:** Verify search results match API product data (names, prices)  
7. **UI Step:** Add first 2 search result products to cart  
8. **UI Step:** Verify products are added to cart (View Cart)  
9. **UI Step:** Note cart contents (product names, quantities, prices)  
10. **UI Step:** Click 'Signup / Login' and login with existing account  
11. **API Step:** If available, call API to get cart contents for logged-in user  
12. **UI Step:** Navigate to Cart page after login  
13. **Verification:** Compare UI cart contents with pre-login state  
14. **Verification:** Verify cart persistence across login session

**Expected Result:**

* UI search results should match API search response  
* Products should be successfully added to cart before login  
* Cart contents should persist after user login  
* Data consistency should be maintained between UI and API  
* User session should properly maintain cart state

### **Test Scenario ID: COMBINED\_002**

**Test Scenario Description:** Verify product catalog data consistency between UI and API

**Test Steps:**

1. **API Step:** Send GET request to retrieve all products  
   * Endpoint: [https://automationexercise.com/api/productsList](https://automationexercise.com/api/productsList)  
   * Store first 10 products data (names, prices, categories, brands)  
2. **UI Step:** Open browser and navigate to [https://automationexercise.com](https://automationexercise.com)  
3. **UI Step:** Click on 'Products' button to view ALL PRODUCTS page  
4. **UI Step:** Extract first 10 products information from UI  
5. **Comparison:** Compare product names between API and UI  
6. **Comparison:** Compare product prices between API and UI  
7. **Comparison:** Compare product categories between API and UI  
8. **UI Step:** Click 'View Product' on first product from API list  
9. **UI Step:** Verify product detail page shows complete information  
10. **Verification:** Confirm product details match API response  
11. **UI Step:** Navigate back and repeat for 3 more products  
12. **API Step:** Get individual product details if API supports it  
13. **Final Verification:** Ensure 100% data consistency between interfaces

**Expected Result:**

* Product information should be identical between UI and API  
* All product details should match exactly (names, prices, categories)  
* Product detail pages should display complete and accurate information  
* No discrepancies should exist between data sources  
* Data integrity should be maintained across interfaces

### **Test Scenario ID: COMBINED\_003**

**Test Scenario Description:** Verify brand-based product filtering integration between UI and API

**Test Steps:**

1. **UI Step:** Navigate to [https://automationexercise.com](https://automationexercise.com)  
2. **UI Step:** Click on 'Products' button  
3. **UI Step:** Observe brands listed in the left sidebar (Polo, H\&M, Madame, etc.)  
4. **UI Step:** Click on 'Polo' brand filter  
5. **UI Step:** Note all displayed Polo products (names, prices, count)  
6. **API Step:** Get all products from API and filter for Polo brand  
   * Use: [https://automationexercise.com/api/productsList](https://automationexercise.com/api/productsList)  
   * Filter response for brand: "Polo"  
7. **Comparison:** Compare UI filtered results with API filtered data  
8. **Verification:** Verify product count matches between UI and API  
9. **UI Step:** Add one Polo product to cart from UI  
10. **UI Step:** Verify cart shows correct Polo product  
11. **UI Step:** Switch to different brand (H\&M) and repeat comparison  
12. **Final Verification:** Ensure brand filtering works consistently

**Expected Result:**

* Brand filtering should show identical products in UI and API  
* Product counts should match exactly between interfaces  
* Cart operations should work correctly with filtered products  
* Brand-based navigation should be consistent and accurate  
* Data filtering logic should be synchronized between UI and API

### **Test Scenario ID: COMBINED\_004**

**Test Scenario Description:** Verify product review submission and data validation (CRUD operations)

**Test Steps:**

1. **UI Step:** Navigate to [https://automationexercise.com](https://automationexercise.com)  
2. **UI Step:** Click on 'Products' button  
3. **UI Step:** Click 'View Product' on first product  
4. **UI Step:** Scroll down to 'Write Your Review' section  
5. **UI Step:** Fill review form:  
   * Name: "Test Reviewer"  
   * Email: "reviewer@test.com"  
   * Review: "This is a comprehensive test review for product quality validation."  
6. **UI Step:** Click 'Submit' button  
7. **UI Step:** Verify success message 'Thank you for your review.' is visible  
8. **API Step:** If available, attempt to retrieve reviews via API  
9. **UI Step:** Refresh product page and check if review appears  
10. **UI Step:** Submit second review with different data to test multiple reviews  
11. **Verification:** Verify review submission creates persistent data  
12. **UI Step:** Navigate to different product and repeat process  
13. **Final Verification:** Confirm review system works across different products

**Expected Result:**

* Review submission should work successfully from UI  
* Success confirmation should be displayed to user  
* Review data should be properly stored and retrievable  
* Multiple reviews should be supported per product  
* Review functionality should be consistent across different products

### **Test Scenario ID: COMBINED\_005**

**Test Scenario Description:** Verify user registration and address validation in checkout process

**Test Steps:**

1. **API Step:** Create new user account via API  
   * Endpoint: [https://automationexercise.com/api/createAccount](https://automationexercise.com/api/createAccount)  
   * Include complete address information in API call  
   * Store address details: first name, last name, company, address, city, state, zipcode  
2. **API Step:** Verify account creation success  
3. **UI Step:** Open browser and navigate to [https://automationexercise.com](https://automationexercise.com)  
4. **UI Step:** Login with API-created account credentials  
5. **UI Step:** Add products to cart (any 2 products)  
6. **UI Step:** Click 'Cart' button and proceed to checkout  
7. **UI Step:** Click 'Proceed To Checkout' button  
8. **UI Step:** In checkout page, verify 'Delivery Address' section  
9. **Verification:** Compare delivery address with API registration data  
10. **UI Step:** Verify 'Billing Address' section  
11. **Verification:** Compare billing address with API registration data  
12. **Verification:** Ensure all address fields match exactly:  
    * Name, Company, Address lines, City, State, Zipcode, Country  
13. **API Step:** Clean up by deleting test account

**Expected Result:**

* Account created via API should be accessible via UI login  
* Address information should be consistent between API and UI  
* Checkout page should display complete and accurate address details  
* Delivery and billing addresses should match registration data  
* Data integrity should be maintained across account creation and checkout

## **Summary**

This test case documentation covers **comprehensive testing scenarios** for the AutomationExercise.com e-commerce application:

### **Test Coverage Statistics:**

* **Total Test Scenarios:** 15  
* **Web UI Tests:** 5 scenarios  
* **API Tests:** 5 scenarios  
* **Integration Tests:** 5 scenarios  
* **Estimated Execution Time:** 4-6 hours for complete manual testing

### **Features Covered:**

* User Authentication (Registration, Login, Logout)  
* Product Management (Search, Browse, Details)  
* Shopping Cart Operations (Add, View, Calculate)  
* Contact Forms and Communication  
* API Endpoint Validation  
* Data Consistency Verification  
* Integration Testing

### **Quality Assurance Standards:**

* All scenarios follow industry-standard documentation format  
* Each test includes detailed step-by-step instructions  
* Clear expected results for validation  
* Comprehensive coverage of user workflows  
* Professional test case structure suitable for automation

**Note:** These test scenarios serve as the foundation for subsequent automation implementation using Playwright (Task 2.1), Robot Framework (Task 2.2), and k6 Performance Testing (Task 2.3).

**Document prepared by:** \[Your Name\]

**Date:** \[Current Date\]

**Version:** 1.0

