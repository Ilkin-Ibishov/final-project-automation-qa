*** Settings ***
Documentation     UI Test Cases for QA Automation Final Project
Resource          ../resources/common.robot
Resource          ../keywords/ui_keywords.robot
Suite Setup       Setup Browser
Suite Teardown    Teardown Browser
Test Setup        Navigate To Homepage
Test Teardown     Take Screenshot On Failure

*** Test Cases ***
User Registration Should Be Successful
    [Documentation]    Verify user can register with valid data
    [Tags]    ui    registration    positive
    ${unique_name}=    Generate Unique Name
    ${unique_email}=    Generate Unique Email
    Complete Registration Process    ${unique_name}    ${unique_email}
    Complete Account Cleanup

User Login Should Be Successful
    [Documentation]    Verify user can login with valid credentials
    [Tags]    ui    login    positive
    Login User    ${VALID_EMAIL}    ${VALID_PASSWORD}    testuser
    Logout User

Product Search Should Return Results
    [Documentation]    Verify product search functionality works
    [Tags]    ui    search    positive
    Search For Product    ${SEARCH_TERM_TOP}
    Verify Search Results    ${SEARCH_TERM_TOP}

Add Product To Cart Should Work
    [Documentation]    Verify adding products to cart functionality
    [Tags]    ui    cart    positive
    Navigate To Products Page
    Add Product To Cart    1
    Continue Shopping
    Add Product To Cart    2
    View Cart
    Verify Cart Contains Products    2

Contact Form Submission Should Be Successful
    [Documentation]    Verify contact form submission works
    [Tags]    ui    contact    positive
    Complete Contact Form Process

User Registration With Invalid Data Should Show Errors
    [Documentation]    Verify registration validation with invalid data
    [Tags]    ui    registration    negative
    Navigate To Signup Login Page
    Fill Signup Form    ${EMPTY}    invalid_email
    Submit Signup Form
    # Note: Website might not show explicit errors, but should not proceed
    Page Should Contain Element    ${NEW_USER_SIGNUP_HEADER}

User Login With Invalid Credentials Should Fail
    [Documentation]    Verify login fails with invalid credentials
    [Tags]    ui    login    negative
    Navigate To Signup Login Page
    Fill Login Form    invalid@email.com    wrongpassword
    Submit Login Form
    # Should remain on login page or show error
    Page Should Contain Element    ${LOGIN_ACCOUNT_HEADER}

Product Search With Empty Term Should Handle Gracefully
    [Documentation]    Verify search handles empty search term
    [Tags]    ui    search    negative
    Navigate To Products Page
    Wait For Element And Input Text    ${SEARCH_INPUT}    ${EMPTY}
    Wait For Element And Click    ${SEARCH_BUTTON}
    # Should handle gracefully without crashing
    Page Should Contain Element    ${ALL_PRODUCTS_HEADER}

Cart Should Be Empty Initially
    [Documentation]    Verify cart is empty when no products added
    [Tags]    ui    cart    negative
    Navigate To Cart Page
    ${product_count}=    Get Element Count    ${CART_PRODUCT_NAMES}
    Should Be Equal As Numbers    ${product_count}    0

Contact Form With Empty Fields Should Validate
    [Documentation]    Verify contact form validation
    [Tags]    ui    contact    negative
    Navigate To Contact Page
    Wait For Element And Click    ${CONTACT_SUBMIT_BUTTON}
    # Should show validation errors or not submit
    Page Should Contain Element    ${CONTACT_HEADER}

User Registration With Special Characters Should Work
    [Documentation]    Verify registration handles special characters
    [Tags]    ui    registration    edge_case
    ${special_name}=    Set Variable    Test-User O'Connor
    ${special_email}=    Set Variable    test.user+special@example.com
    Complete Registration Process    ${special_name}    ${special_email}
    Complete Account Cleanup

Multiple Product Search Should Work
    [Documentation]    Verify multiple product searches work correctly
    [Tags]    ui    search    edge_case
    Search For Product    ${SEARCH_TERM_DRESS}
    Verify Search Results    ${SEARCH_TERM_DRESS}
    Navigate To Products Page
    Search For Product    ${SEARCH_TERM_BLUE}
    Verify Search Results    ${SEARCH_TERM_BLUE}

Cart Persistence After Login Should Work
    [Documentation]    Verify cart contents persist after login
    [Tags]    ui    cart    edge_case
    Navigate To Products Page
    Add Product To Cart    1
    View Cart
    ${cart_count_before}=    Get Element Count    ${CART_PRODUCT_NAMES}
    Login User    ${VALID_EMAIL}    ${VALID_PASSWORD}    testuser
    Navigate To Cart Page
    ${cart_count_after}=    Get Element Count    ${CART_PRODUCT_NAMES}
    Should Be Equal As Numbers    ${cart_count_after}    ${cart_count_before}
    Logout User

Contact Form With File Upload Should Work
    [Documentation]    Verify contact form with file upload
    [Tags]    ui    contact    edge_case
    Navigate To Contact Page
    Wait For Element And Input Text    ${CONTACT_NAME_INPUT}    ${CONTACT_NAME}
    Wait For Element And Input Text    ${CONTACT_EMAIL_INPUT}    ${CONTACT_EMAIL}
    Wait For Element And Input Text    ${CONTACT_SUBJECT_INPUT}    ${CONTACT_SUBJECT}
    Wait For Element And Input Text    ${CONTACT_MESSAGE_INPUT}    ${CONTACT_MESSAGE}
    # Create a test file for upload
    Create File    test_upload.txt    This is a test file for upload
    Upload Test File    test_upload.txt
    Submit Contact Form
    Verify Contact Success
    Remove File    test_upload.txt 