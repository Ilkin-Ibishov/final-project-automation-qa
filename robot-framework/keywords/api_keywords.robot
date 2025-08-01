*** Settings ***
Documentation     API testing keywords for QA Automation Final Project
Library           RequestsLibrary
Library           Collections
Resource          ../resources/common.robot

*** Keywords ***
# API Setup Keywords
Create Session For API
    [Documentation]    Create HTTP session for API testing
    Create Session    automationexercise    ${API_BASE_URL}    verify=False
    Log    Created API session for: ${API_BASE_URL}

# Products API Keywords
Get All Products
    [Documentation]    Get all products from API
    ${response}=    GET On Session    automationexercise    ${API_PRODUCTS_LIST}
    Status Should Be    200    ${response}
    ${json_response}=    Set Variable    ${response.json()}
    Dictionary Should Contain Key    ${json_response}    products
    ${products_count}=    Get Length    ${json_response}[products]
    Should Be True    ${products_count} > 0    No products returned from API
    Log    Retrieved ${products_count} products from API
    [Return]    ${json_response}

Verify Products Response Structure
    [Arguments]    ${response}
    [Documentation]    Verify products API response structure
    Dictionary Should Contain Key    ${response}    products
    ${products}=    Set Variable    ${response}[products]
    Should Not Be Empty    ${products}
    
    # Verify first product structure
    ${first_product}=    Get From List    ${products}    0
    Dictionary Should Contain Key    ${first_product}    id
    Dictionary Should Contain Key    ${first_product}    name
    Dictionary Should Contain Key    ${first_product}    price
    Dictionary Should Contain Key    ${first_product}    brand
    Dictionary Should Contain Key    ${first_product}    category
    Log    Products response structure verified successfully

# User Account API Keywords
Create User Account Via API
    [Arguments]    ${name}    ${email}    ${password}=${TEST_PASSWORD}
    [Documentation]    Create user account via API
    ${data}=    Create Dictionary
    ...    name=${name}
    ...    email=${email}
    ...    password=${password}
    ...    title=Mr
    ...    birth_date=15
    ...    birth_month=1
    ...    birth_year=1990
    ...    firstname=${TEST_FIRST_NAME}
    ...    lastname=${TEST_LAST_NAME}
    ...    company=${TEST_COMPANY}
    ...    address1=${TEST_ADDRESS}
    ...    country=${TEST_COUNTRY}
    ...    zipcode=${TEST_ZIPCODE}
    ...    state=${TEST_STATE}
    ...    city=${TEST_CITY}
    ...    mobile_number=${TEST_MOBILE}
    
    ${response}=    POST On Session    automationexercise    ${API_CREATE_ACCOUNT}    data=${data}
    Status Should Be    200    ${response}
    Log    Created user account via API: ${email}
    [Return]    ${response}

Get User Details Via API
    [Arguments]    ${email}
    [Documentation]    Get user details via API
    ${params}=    Create Dictionary    email=${email}
    ${response}=    GET On Session    automationexercise    ${API_GET_USER_DETAILS}    params=${params}
    Status Should Be    200    ${response}
    Log    Retrieved user details via API: ${email}
    [Return]    ${response}

Delete User Account Via API
    [Arguments]    ${email}    ${password}
    [Documentation]    Delete user account via API
    ${params}=    Create Dictionary    email=${email}    password=${password}
    ${response}=    DELETE On Session    automationexercise    ${API_DELETE_ACCOUNT}    params=${params}
    Status Should Be    200    ${response}
    Log    Deleted user account via API: ${email}
    [Return]    ${response}

# Search API Keywords
Search Products Via API
    [Arguments]    ${search_term}
    [Documentation]    Search products via API
    ${data}=    Create Dictionary    search_product=${search_term}
    ${response}=    POST On Session    automationexercise    ${API_SEARCH_PRODUCT}    data=${data}
    Status Should Be    200    ${response}
    ${json_response}=    Set Variable    ${response.json()}
    Dictionary Should Contain Key    ${json_response}    products
    Log    Searched products via API: ${search_term}
    [Return]    ${json_response}

Verify Search Results Via API
    [Arguments]    ${response}    ${search_term}
    [Documentation]    Verify search results contain search term
    ${products}=    Set Variable    ${response}[products]
    ${product_count}=    Get Length    ${products}
    Should Be True    ${product_count} > 0    No products found for search term: ${search_term}
    
    # Verify products contain search term
    FOR    ${product}    IN    @{products}
        ${product_name}=    Set Variable    ${product}[name]
        Should Contain    ${product_name}    ${search_term}
    END
    Log    Verified ${product_count} products contain search term: ${search_term}

# API Validation Keywords
Verify API Response Time
    [Arguments]    ${response}    ${max_time}=3000
    [Documentation]    Verify API response time is within acceptable limits
    ${response_time}=    Set Variable    ${response.elapsed.total_seconds() * 1000}
    Should Be True    ${response_time} < ${max_time}    API response time ${response_time}ms exceeds limit ${max_time}ms
    Log    API response time: ${response_time}ms (within limit: ${max_time}ms)

Verify API Response Headers
    [Arguments]    ${response}
    [Documentation]    Verify API response headers
    ${content_type}=    Get From Dictionary    ${response.headers}    content-type
    Should Contain    ${content_type}    application/json    API response should be JSON
    Log    API response headers verified successfully

# Error Handling Keywords
Test API With Invalid Data
    [Arguments]    ${endpoint}    ${invalid_data}
    [Documentation]    Test API with invalid data
    ${response}=    POST On Session    automationexercise    ${endpoint}    data=${invalid_data}
    Log    Tested API with invalid data: ${endpoint}
    [Return]    ${response}

Test API With Non-existent Resource
    [Arguments]    ${endpoint}    ${params}
    [Documentation]    Test API with non-existent resource
    ${response}=    GET On Session    automationexercise    ${endpoint}    params=${params}
    Log    Tested API with non-existent resource: ${endpoint}
    [Return]    ${response}

# Complete API Workflow Keywords
Complete User Lifecycle Via API
    [Arguments]    ${name}    ${email}    ${password}=${TEST_PASSWORD}
    [Documentation]    Complete full user lifecycle via API (create, get, delete)
    # Create account
    ${create_response}=    Create User Account Via API    ${name}    ${email}    ${password}
    Verify API Response Time    ${create_response}
    
    # Get user details
    ${get_response}=    Get User Details Via API    ${email}
    Verify API Response Time    ${get_response}
    
    # Delete account
    ${delete_response}=    Delete User Account Via API    ${email}    ${password}
    Verify API Response Time    ${delete_response}
    
    Log    Completed full user lifecycle via API: ${email}
    [Return]    ${create_response}    ${get_response}    ${delete_response}

Test Product Search Workflow Via API
    [Arguments]    ${search_term}
    [Documentation]    Test complete product search workflow via API
    # Search products
    ${search_response}=    Search Products Via API    ${search_term}
    Verify API Response Time    ${search_response}
    
    # Verify search results
    Verify Search Results Via API    ${search_response}    ${search_term}
    
    Log    Completed product search workflow via API: ${search_term}
    [Return]    ${search_response}

# Performance Testing Keywords
Test API Performance
    [Arguments]    ${endpoint}    ${iterations}=5
    [Documentation]    Test API performance with multiple requests
    @{response_times}=    Create List
    
    FOR    ${i}    IN RANGE    ${iterations}
        ${start_time}=    Get Time    epoch
        ${response}=    GET On Session    automationexercise    ${endpoint}
        ${end_time}=    Get Time    epoch
        ${response_time}=    Evaluate    (${end_time} - ${start_time}) * 1000
        Append To List    ${response_times}    ${response_time}
        Status Should Be    200    ${response}
    END
    
    ${avg_response_time}=    Evaluate    sum(${response_times}) / len(${response_times})
    Log    Average API response time: ${avg_response_time}ms for ${iterations} requests
    [Return]    ${avg_response_time} 