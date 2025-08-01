*** Variables ***
# Base URLs
${BASE_URL}                    https://automationexercise.com
${API_BASE_URL}                https://automationexercise.com/api

# Test Data
${VALID_EMAIL}                 testuser@automationexercise.com
${VALID_PASSWORD}              password123
${TEST_USER_NAME}              TestUser
${TEST_USER_EMAIL}             testuser_${EMPTY}
${TEST_PASSWORD}               TestPassword123!
${TEST_FIRST_NAME}             Test
${TEST_LAST_NAME}              User
${TEST_COMPANY}                QA Test Company
${TEST_ADDRESS}                123 Test Street
${TEST_ADDRESS2}               Apartment 4B
${TEST_COUNTRY}                United States
${TEST_STATE}                  California
${TEST_CITY}                   Los Angeles
${TEST_ZIPCODE}                90210
${TEST_MOBILE}                 1234567890

# Search Terms
${SEARCH_TERM_TOP}             Top
${SEARCH_TERM_DRESS}           Dress
${SEARCH_TERM_BLUE}            Blue

# Contact Form Data
${CONTACT_NAME}                Test Contact User
${CONTACT_EMAIL}               contact@test.com
${CONTACT_SUBJECT}             Test Subject - Automation Testing
${CONTACT_MESSAGE}             This is a test message for contact form validation.

# Browser Settings
${BROWSER}                     chrome
${BROWSER_HEADLESS}            ${FALSE}
${IMPLICIT_WAIT}               10s
${PAGE_LOAD_TIMEOUT}           30s

# API Endpoints
${API_PRODUCTS_LIST}           productsList
${API_CREATE_ACCOUNT}          createAccount
${API_GET_USER_DETAILS}        getUserDetailByEmail
${API_DELETE_ACCOUNT}          deleteAccount
${API_SEARCH_PRODUCT}          searchProduct

# Expected Messages
${ACCOUNT_CREATED_MESSAGE}     ACCOUNT CREATED!
${ACCOUNT_DELETED_MESSAGE}     ACCOUNT DELETED!
${LOGIN_SUCCESS_MESSAGE}       Logged in as
${CONTACT_SUCCESS_MESSAGE}     Success! Your details have been submitted successfully. 