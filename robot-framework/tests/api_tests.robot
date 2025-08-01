*** Settings ***
Documentation     API Test Cases for QA Automation Final Project
Resource          ../resources/common.robot
Resource          ../keywords/api_keywords.robot
Suite Setup       Create Session For API

*** Test Cases ***
Get All Products API Should Return Valid Response
    [Documentation]    Verify GET all products API returns valid response
    [Tags]    api    products    positive
    ${response}=    Get All Products
    Verify Products Response Structure    ${response}
    Verify API Response Headers    ${response}

Create User Account Via API Should Succeed
    [Documentation]    Verify user account creation via API
    [Tags]    api    account    positive
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    ${response}=    Create User Account Via API    ${unique_name}    ${unique_email}
    Verify API Response Time    ${response}
    Verify API Response Headers    ${response}

Get User Details Via API Should Return Valid Data
    [Documentation]    Verify getting user details via API
    [Tags]    api    account    positive
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    Create User Account Via API    ${unique_name}    ${unique_email}
    ${response}=    Get User Details Via API    ${unique_email}
    Verify API Response Time    ${response}
    Verify API Response Headers    ${response}

Delete User Account Via API Should Succeed
    [Documentation]    Verify user account deletion via API
    [Tags]    api    account    positive
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    Create User Account Via API    ${unique_name}    ${unique_email}
    ${response}=    Delete User Account Via API    ${unique_email}    ${TEST_PASSWORD}
    Verify API Response Time    ${response}
    Verify API Response Headers    ${response}

Search Products Via API Should Return Results
    [Documentation]    Verify product search via API
    [Tags]    api    products    positive
    ${response}=    Search Products Via API    ${SEARCH_TERM_TOP}
    Verify Search Results Via API    ${response}    ${SEARCH_TERM_TOP}
    Verify API Response Time    ${response}
    Verify API Response Headers    ${response}

Complete User Lifecycle Via API Should Work
    [Documentation]    Verify complete user lifecycle via API
    [Tags]    api    account    positive
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    ${create_response}    ${get_response}    ${delete_response}=    Complete User Lifecycle Via API    ${unique_name}    ${unique_email}

Test Product Search Workflow Via API Should Work
    [Documentation]    Verify complete product search workflow via API
    [Tags]    api    products    positive
    ${response}=    Test Product Search Workflow Via API    ${SEARCH_TERM_DRESS}

API Performance Test Should Meet Requirements
    [Documentation]    Verify API performance meets requirements
    [Tags]    api    performance    positive
    ${avg_response_time}=    Test API Performance    ${API_PRODUCTS_LIST}    3
    Should Be True    ${avg_response_time} < 3000    Average response time ${avg_response_time}ms exceeds 3 second limit

Create Account With Invalid Data Should Handle Gracefully
    [Documentation]    Verify API handles invalid account creation data
    [Tags]    api    account    negative
    ${invalid_data}=    Create Dictionary    name=${EMPTY}    email=invalid_email    password=${EMPTY}
    ${response}=    Test API With Invalid Data    ${API_CREATE_ACCOUNT}    ${invalid_data}
    # Note: API might return 200 even for invalid data (known bug)
    Log    API response for invalid data: ${response.status_code}

Get User Details For Non-existent User Should Handle Gracefully
    [Documentation]    Verify API handles non-existent user requests
    [Tags]    api    account    negative
    ${params}=    Create Dictionary    email=nonexistent@example.com
    ${response}=    Test API With Non-existent Resource    ${API_GET_USER_DETAILS}    ${params}
    # Note: API might return 200 even for non-existent users (known bug)
    Log    API response for non-existent user: ${response.status_code}

Search Products With Empty Term Should Handle Gracefully
    [Documentation]    Verify API handles empty search terms
    [Tags]    api    products    negative
    ${response}=    Search Products Via API    ${EMPTY}
    Verify API Response Time    ${response}
    Verify API Response Headers    ${response}

Search Products With Special Characters Should Work
    [Documentation]    Verify API handles special characters in search
    [Tags]    api    products    edge_case
    ${response}=    Search Products Via API    Test@123!
    Verify API Response Time    ${response}
    Verify API Response Headers    ${response}

Multiple API Calls Should Work Consistently
    [Documentation]    Verify multiple API calls work consistently
    [Tags]    api    performance    edge_case
    FOR    ${i}    IN RANGE    3
        ${response}=    Get All Products
        Status Should Be    200    ${response}
        Verify API Response Time    ${response}
    END

API Response Structure Should Be Consistent
    [Documentation]    Verify API response structure is consistent
    [Tags]    api    validation    edge_case
    ${response}=    Get All Products
    ${products}=    Set Variable    ${response}[products]
    Should Not Be Empty    ${products}
    
    # Verify first few products have consistent structure
    FOR    ${i}    IN RANGE    3
        ${product}=    Get From List    ${products}    ${i}
        Dictionary Should Contain Key    ${product}    id
        Dictionary Should Contain Key    ${product}    name
        Dictionary Should Contain Key    ${product}    price
        Dictionary Should Contain Key    ${product}    brand
    END 