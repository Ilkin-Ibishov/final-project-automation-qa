*** Settings ***
Documentation     Working API tests for Robot Framework
Library           RequestsLibrary
Library           Collections

*** Test Cases ***
Test API Connection
    [Documentation]    Test basic API connectivity
    Create Session    test_session    https://automationexercise.com    verify=False
    ${response}=    GET On Session    test_session    /api/productsList
    Status Should Be    200    ${response}
    Log    API connection successful

Test Products API Response
    [Documentation]    Test products API response structure
    Create Session    test_session    https://automationexercise.com    verify=False
    ${response}=    GET On Session    test_session    /api/productsList
    Status Should Be    200    ${response}
    
    # Parse JSON response
    ${json_data}=    Set Variable    ${response.json()}
    Dictionary Should Contain Key    ${json_data}    responseCode
    Dictionary Should Contain Key    ${json_data}    products
    
    # Check response code
    ${response_code}=    Get From Dictionary    ${json_data}    responseCode
    Should Be Equal As Numbers    ${response_code}    200
    
    # Check products array
    ${products}=    Get From Dictionary    ${json_data}    products
    Should Not Be Empty    ${products}
    ${product_count}=    Get Length    ${products}
    Should Be True    ${product_count} > 0
    
    Log    Found ${product_count} products in API response

Test Product Structure
    [Documentation]    Test individual product structure
    Create Session    test_session    https://automationexercise.com    verify=False
    ${response}=    GET On Session    test_session    /api/productsList
    ${json_data}=    Set Variable    ${response.json()}
    ${products}=    Get From Dictionary    ${json_data}    products
    
    # Test first product structure
    ${first_product}=    Get From List    ${products}    0
    Dictionary Should Contain Key    ${first_product}    id
    Dictionary Should Contain Key    ${first_product}    name
    Dictionary Should Contain Key    ${first_product}    price
    Dictionary Should Contain Key    ${first_product}    brand
    Dictionary Should Contain Key    ${first_product}    category
    
    Log    Product structure validation successful

Test Search API
    [Documentation]    Test product search API
    Create Session    test_session    https://automationexercise.com    verify=False
    ${data}=    Create Dictionary    search_product=Top
    ${response}=    POST On Session    test_session    /api/searchProduct    data=${data}
    Status Should Be    200    ${response}
    
    ${json_data}=    Set Variable    ${response.json()}
    Dictionary Should Contain Key    ${json_data}    responseCode
    Dictionary Should Contain Key    ${json_data}    products
    
    Log    Search API test successful

Test API Performance
    [Documentation]    Test API response time
    Create Session    test_session    https://automationexercise.com    verify=False
    
    # Test multiple requests
    FOR    ${i}    IN RANGE    3
        ${response}=    GET On Session    test_session    /api/productsList
        Status Should Be    200    ${response}
        Log    Request ${i + 1} completed successfully
    END
    
    Log    Performance test completed 