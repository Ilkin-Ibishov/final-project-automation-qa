*** Settings ***
Documentation     UI automation keywords for QA Automation Final Project
Resource          ../resources/common.robot

*** Keywords ***
# User Registration Keywords
Fill Signup Form
    [Arguments]    ${name}    ${email}
    [Documentation]    Fill the signup form with user data
    Wait For Element And Input Text    ${SIGNUP_NAME_INPUT}    ${name}
    Wait For Element And Input Text    ${SIGNUP_EMAIL_INPUT}    ${email}
    Log    Filled signup form with name: ${name} and email: ${email}

Submit Signup Form
    [Documentation]    Submit the signup form
    Wait For Element And Click    ${SIGNUP_BUTTON}
    Log    Submitted signup form

Fill Account Information
    [Arguments]    ${password}=${TEST_PASSWORD}
    [Documentation]    Fill account information form
    Wait Until Page Contains Element    ${ACCOUNT_INFO_HEADER}    timeout=10s
    Wait For Element And Click    ${TITLE_MR_RADIO}
    Wait For Element And Input Text    ${PASSWORD_INPUT}    ${password}
    Wait For Element And Select From List    ${DAY_DROPDOWN}    15
    Wait For Element And Select From List    ${MONTH_DROPDOWN}    1
    Wait For Element And Select From List    ${YEAR_DROPDOWN}    1990
    Select Checkbox    ${NEWSLETTER_CHECKBOX}
    Select Checkbox    ${SPECIAL_OFFERS_CHECKBOX}
    Log    Filled account information form

Fill Address Information
    [Arguments]    ${first_name}=${TEST_FIRST_NAME}    ${last_name}=${TEST_LAST_NAME}    ${company}=${TEST_COMPANY}    ${address}=${TEST_ADDRESS}    ${address2}=${TEST_ADDRESS2}    ${country}=${TEST_COUNTRY}    ${state}=${TEST_STATE}    ${city}=${TEST_CITY}    ${zipcode}=${TEST_ZIPCODE}    ${mobile}=${TEST_MOBILE}
    [Documentation]    Fill address information form
    Wait For Element And Input Text    ${FIRST_NAME_INPUT}    ${first_name}
    Wait For Element And Input Text    ${LAST_NAME_INPUT}    ${last_name}
    Wait For Element And Input Text    ${COMPANY_INPUT}    ${company}
    Wait For Element And Input Text    ${ADDRESS1_INPUT}    ${address}
    Wait For Element And Input Text    ${ADDRESS2_INPUT}    ${address2}
    Wait For Element And Select From List    ${COUNTRY_DROPDOWN}    ${country}
    Wait For Element And Input Text    ${STATE_INPUT}    ${state}
    Wait For Element And Input Text    ${CITY_INPUT}    ${city}
    Wait For Element And Input Text    ${ZIPCODE_INPUT}    ${zipcode}
    Wait For Element And Input Text    ${MOBILE_NUMBER_INPUT}    ${mobile}
    Log    Filled address information form

Create Account
    [Documentation]    Click create account button
    Wait For Element And Click    ${CREATE_ACCOUNT_BUTTON}
    Log    Clicked create account button

Verify Account Created
    [Documentation]    Verify account was created successfully
    Wait Until Page Contains Element    ${ACCOUNT_CREATED_HEADER}    timeout=10s
    Verify Element Contains Text    ${ACCOUNT_CREATED_HEADER}    ${ACCOUNT_CREATED_MESSAGE}
    Log    Account created successfully verified

Complete Registration Process
    [Arguments]    ${name}    ${email}    ${password}=${TEST_PASSWORD}
    [Documentation]    Complete full registration process
    Navigate To Signup Login Page
    Fill Signup Form    ${name}    ${email}
    Submit Signup Form
    Fill Account Information    ${password}
    Fill Address Information
    Create Account
    Verify Account Created
    Log    Completed full registration process for: ${name}

# User Login Keywords
Fill Login Form
    [Arguments]    ${email}    ${password}
    [Documentation]    Fill login form with credentials
    Wait For Element And Input Text    ${LOGIN_EMAIL_INPUT}    ${email}
    Wait For Element And Input Text    ${LOGIN_PASSWORD_INPUT}    ${password}
    Log    Filled login form with email: ${email}

Submit Login Form
    [Documentation]    Submit login form
    Wait For Element And Click    ${LOGIN_BUTTON}
    Log    Submitted login form

Verify Login Success
    [Arguments]    ${username}
    [Documentation]    Verify successful login
    Wait Until Page Contains Element    ${LOGGED_IN_AS_TEXT}    timeout=10s
    Verify Element Contains Text    ${LOGGED_IN_AS_TEXT}    ${username}
    Log    Login successful for user: ${username}

Login User
    [Arguments]    ${email}    ${password}    ${username}
    [Documentation]    Complete login process
    Navigate To Signup Login Page
    Fill Login Form    ${email}    ${password}
    Submit Login Form
    Verify Login Success    ${username}
    Log    User logged in successfully: ${username}

Logout User
    [Documentation]    Logout current user
    Wait For Element And Click    ${LOGOUT_BUTTON}
    Wait Until Page Contains Element    ${NEW_USER_SIGNUP_HEADER}    timeout=10s
    Log    User logged out successfully

# Product Search Keywords
Search For Product
    [Arguments]    ${search_term}
    [Documentation]    Search for a product
    Navigate To Products Page
    Wait For Element And Input Text    ${SEARCH_INPUT}    ${search_term}
    Wait For Element And Click    ${SEARCH_BUTTON}
    Wait Until Page Contains Element    ${SEARCHED_PRODUCTS_HEADER}    timeout=10s
    Log    Searched for product: ${search_term}

Verify Search Results
    [Arguments]    ${search_term}
    [Documentation]    Verify search results contain the search term
    ${product_count}=    Get Element Count    ${PRODUCT_ITEMS}
    Should Be True    ${product_count} > 0    No products found in search results
    Log    Found ${product_count} products for search term: ${search_term}

Add Product To Cart
    [Arguments]    ${product_index}=1
    [Documentation]    Add product to cart by index
    ${add_to_cart_locator}=    Set Variable    (${ADD_TO_CART_BUTTON})[${product_index}]
    Wait For Element And Click    ${add_to_cart_locator}
    Wait Until Page Contains Element    ${VIEW_CART_BUTTON}    timeout=10s
    Log    Added product ${product_index} to cart

Continue Shopping
    [Documentation]    Click continue shopping button
    Wait For Element And Click    ${CONTINUE_SHOPPING_BUTTON}
    Wait For Page Load
    Log    Continued shopping

View Cart
    [Documentation]    Navigate to cart page
    Wait For Element And Click    ${VIEW_CART_BUTTON}
    Wait Until Page Contains Element    ${CART_PAGE_HEADER}    timeout=10s
    Log    Navigated to cart page

Verify Cart Contains Products
    [Arguments]    ${expected_count}
    [Documentation]    Verify cart contains expected number of products
    ${actual_count}=    Get Element Count    ${CART_PRODUCT_NAMES}
    Should Be Equal As Numbers    ${actual_count}    ${expected_count}
    Log    Cart contains ${actual_count} products as expected

# Contact Form Keywords
Fill Contact Form
    [Arguments]    ${name}=${CONTACT_NAME}    ${email}=${CONTACT_EMAIL}    ${subject}=${CONTACT_SUBJECT}    ${message}=${CONTACT_MESSAGE}
    [Documentation]    Fill contact form with data
    Navigate To Contact Page
    Wait For Element And Input Text    ${CONTACT_NAME_INPUT}    ${name}
    Wait For Element And Input Text    ${CONTACT_EMAIL_INPUT}    ${email}
    Wait For Element And Input Text    ${CONTACT_SUBJECT_INPUT}    ${subject}
    Wait For Element And Input Text    ${CONTACT_MESSAGE_INPUT}    ${message}
    Log    Filled contact form with data

Upload Test File
    [Arguments]    ${file_path}
    [Documentation]    Upload file to contact form
    Wait Until Element Is Visible    ${CONTACT_FILE_UPLOAD}    timeout=10s
    Choose File    ${CONTACT_FILE_UPLOAD}    ${file_path}
    Log    Uploaded file: ${file_path}

Submit Contact Form
    [Documentation]    Submit contact form
    Wait For Element And Click    ${CONTACT_SUBMIT_BUTTON}
    Handle Alert
    Log    Submitted contact form

Verify Contact Success
    [Documentation]    Verify contact form submission success
    Wait Until Page Contains Element    ${CONTACT_SUCCESS_MESSAGE}    timeout=10s
    Verify Element Contains Text    ${CONTACT_SUCCESS_MESSAGE}    ${CONTACT_SUCCESS_MESSAGE}
    Log    Contact form submitted successfully

Complete Contact Form Process
    [Arguments]    ${name}=${CONTACT_NAME}    ${email}=${CONTACT_EMAIL}    ${subject}=${CONTACT_SUBJECT}    ${message}=${CONTACT_MESSAGE}
    [Documentation]    Complete full contact form process
    Fill Contact Form    ${name}    ${email}    ${subject}    ${message}
    Submit Contact Form
    Verify Contact Success
    Log    Completed contact form process

# Account Management Keywords
Delete Account
    [Documentation]    Delete current user account
    Wait For Element And Click    ${DELETE_ACCOUNT_BUTTON}
    Wait Until Page Contains Element    ${ACCOUNT_DELETED_HEADER}    timeout=10s
    Verify Element Contains Text    ${ACCOUNT_DELETED_HEADER}    ${ACCOUNT_DELETED_MESSAGE}
    Log    Account deleted successfully

Continue After Account Deletion
    [Documentation]    Click continue button after account deletion
    Wait For Element And Click    ${CONTINUE_BUTTON}
    Wait Until Page Contains Element    ${HOME_PAGE_HEADER}    timeout=10s
    Log    Continued after account deletion

Complete Account Cleanup
    [Documentation]    Complete account deletion and cleanup
    Delete Account
    Continue After Account Deletion
    Log    Completed account cleanup process 