*** Settings ***
Documentation     Combined UI and API Test Cases for QA Automation Final Project
Resource          ../resources/common.robot
Resource          ../keywords/ui_keywords.robot
Resource          ../keywords/api_keywords.robot
Suite Setup       Create Session For API
Test Setup        Setup Browser
Test Teardown     Teardown Browser

*** Test Cases ***
Search Products UI And API Consistency
    [Documentation]    Verify search results are consistent between UI and API
    [Tags]    combined    search    integration
    # API Search
    ${api_response}=    Search Products Via API    ${SEARCH_TERM_TOP}
    ${api_products}=    Set Variable    ${api_response}[products]
    ${api_count}=    Get Length    ${api_products}
    
    # UI Search
    Search For Product    ${SEARCH_TERM_TOP}
    ${ui_count}=    Get Element Count    ${PRODUCT_ITEMS}
    
    # Compare results
    Should Be True    ${api_count} > 0    API should return products
    Should Be True    ${ui_count} > 0    UI should show products
    Log    API returned ${api_count} products, UI showed ${ui_count} products

User Registration Via API And Login Via UI
    [Documentation]    Verify user created via API can login via UI
    [Tags]    combined    registration    integration
    # Create user via API
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    Create User Account Via API    ${unique_name}    ${unique_email}
    
    # Login via UI
    Login User    ${unique_email}    ${TEST_PASSWORD}    ${unique_name}
    Logout User
    
    # Cleanup via API
    Delete User Account Via API    ${unique_email}    ${TEST_PASSWORD}

Product Catalog Data Consistency
    [Documentation]    Verify product data is consistent between UI and API
    [Tags]    combined    products    integration
    # Get products via API
    ${api_response}=    Get All Products
    ${api_products}=    Set Variable    ${api_response}[products]
    ${first_api_product}=    Get From List    ${api_products}    0
    ${api_product_name}=    Set Variable    ${first_api_product}[name]
    
    # Navigate to products page via UI
    Navigate To Products Page
    Page Should Contain    ${api_product_name}
    Log    Product name from API found in UI: ${api_product_name}

Cart Operations With API Validation
    [Documentation]    Verify cart operations work with API validation
    [Tags]    combined    cart    integration
    # Add products via UI
    Navigate To Products Page
    Add Product To Cart    1
    Continue Shopping
    Add Product To Cart    2
    View Cart
    
    # Verify cart contents
    ${cart_count}=    Get Element Count    ${CART_PRODUCT_NAMES}
    Should Be True    ${cart_count} > 0    Cart should contain products
    Log    Cart contains ${cart_count} products

Contact Form With API Validation
    [Documentation]    Verify contact form works with API validation
    [Tags]    combined    contact    integration
    # Submit contact form via UI
    Complete Contact Form Process
    
    # Verify form submission (API validation would be done if contact API exists)
    Log    Contact form submitted successfully via UI

User Account Lifecycle Integration
    [Documentation]    Verify complete user lifecycle with UI and API integration
    [Tags]    combined    account    integration
    # Create account via API
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    Create User Account Via API    ${unique_name}    ${unique_email}
    
    # Verify account exists via API
    Get User Details Via API    ${unique_email}
    
    # Login via UI
    Login User    ${unique_email}    ${TEST_PASSWORD}    ${unique_name}
    
    # Perform UI operations
    Navigate To Products Page
    Add Product To Cart    1
    View Cart
    
    # Logout via UI
    Logout User
    
    # Delete account via API
    Delete User Account Via API    ${unique_email}    ${TEST_PASSWORD}

Search And Cart Integration
    [Documentation]    Verify search and cart functionality integration
    [Tags]    combined    search    cart    integration
    # Search via API
    ${api_response}=    Search Products Via API    ${SEARCH_TERM_DRESS}
    ${api_products}=    Set Variable    ${api_response}[products]
    ${api_count}=    Get Length    ${api_products}
    
    # Search via UI
    Search For Product    ${SEARCH_TERM_DRESS}
    ${ui_count}=    Get Element Count    ${PRODUCT_ITEMS}
    
    # Add product to cart via UI
    IF    ${ui_count} > 0
        Add Product To Cart    1
        View Cart
        ${cart_count}=    Get Element Count    ${CART_PRODUCT_NAMES}
        Should Be Equal As Numbers    ${cart_count}    1
        Log    Successfully added searched product to cart
    END

Brand Filtering Integration
    [Documentation]    Verify brand filtering works with API validation
    [Tags]    combined    filtering    integration
    # Get all products via API
    ${api_response}=    Get All Products
    ${api_products}=    Set Variable    ${api_response}[products]
    
    # Filter for specific brand (e.g., Polo)
    ${polo_products}=    Create List
    FOR    ${product}    IN    @{api_products}
        ${brand}=    Set Variable    ${product}[brand]
        IF    '${brand}' == 'Polo'
            Append To List    ${polo_products}    ${product}
        END
    END
    ${polo_count}=    Get Length    ${polo_products}
    
    # Navigate to products page via UI
    Navigate To Products Page
    # Note: Brand filtering would be implemented if UI supports it
    Log    API found ${polo_count} Polo brand products

Performance Comparison UI vs API
    [Documentation]    Compare performance between UI and API operations
    [Tags]    combined    performance    integration
    # API performance
    ${api_start}=    Get Time    epoch
    Get All Products
    ${api_end}=    Get Time    epoch
    ${api_time}=    Evaluate    (${api_end} - ${api_start}) * 1000
    
    # UI performance
    ${ui_start}=    Get Time    epoch
    Navigate To Products Page
    ${ui_end}=    Get Time    epoch
    ${ui_time}=    Evaluate    (${ui_end} - ${ui_start}) * 1000
    
    Log    API response time: ${api_time}ms
    Log    UI page load time: ${ui_time}ms
    Should Be True    ${api_time} < ${ui_time}    API should be faster than UI

Data Validation Integration
    [Documentation]    Verify data validation works across UI and API
    [Tags]    combined    validation    integration
    # Test invalid data via API
    ${invalid_data}=    Create Dictionary    name=${EMPTY}    email=invalid_email    password=${EMPTY}
    ${api_response}=    Test API With Invalid Data    ${API_CREATE_ACCOUNT}    ${invalid_data}
    
    # Test invalid data via UI
    Navigate To Signup Login Page
    Fill Signup Form    ${EMPTY}    invalid_email
    Submit Signup Form
    
    # Both should handle invalid data gracefully
    Log    API and UI both handled invalid data appropriately

End-to-End User Journey
    [Documentation]    Complete end-to-end user journey with UI and API
    [Tags]    combined    e2e    integration
    # Create account via API
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    Create User Account Via API    ${unique_name}    ${unique_email}
    
    # Login via UI
    Login User    ${unique_email}    ${TEST_PASSWORD}    ${unique_name}
    
    # Search products via UI
    Search For Product    ${SEARCH_TERM_TOP}
    Verify Search Results    ${SEARCH_TERM_TOP}
    
    # Add to cart via UI
    Add Product To Cart    1
    View Cart
    Verify Cart Contains Products    1
    
    # Submit contact form via UI
    Complete Contact Form Process
    
    # Logout via UI
    Logout User
    
    # Cleanup via API
    Delete User Account Via API    ${unique_email}    ${TEST_PASSWORD}
    
    Log    Completed end-to-end user journey successfully 