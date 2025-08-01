*** Settings ***
Documentation     Common resources and keywords for QA Automation Final Project
Library           SeleniumLibrary
Library           RequestsLibrary
Library           Collections
Library           DateTime
Resource          variables.robot
Resource          locators.robot

*** Keywords ***
Setup Browser
    [Documentation]    Initialize browser with proper settings
    Open Browser    ${BASE_URL}    ${BROWSER}
    Set Window Size    1920    1080
    Set Selenium Implicit Wait    ${IMPLICIT_WAIT}
    Set Selenium Timeout    ${PAGE_LOAD_TIMEOUT}

Teardown Browser
    [Documentation]    Close browser and cleanup
    Close All Browsers

Navigate To Homepage
    [Documentation]    Navigate to the main homepage
    Go To    ${BASE_URL}
    Wait Until Page Contains Element    ${HOME_PAGE_HEADER}    timeout=10s
    Log    Successfully navigated to homepage

Verify Homepage Loaded
    [Documentation]    Verify that homepage is properly loaded
    Wait Until Page Contains Element    ${HOME_PAGE_HEADER}    timeout=10s
    Page Should Contain Element    ${SLIDER}
    Page Should Contain Element    ${CATEGORIES_SECTION}
    Log    Homepage loaded successfully

Navigate To Signup Login Page
    [Documentation]    Navigate to signup/login page
    Click Element    ${SIGNUP_LOGIN_BUTTON}
    Wait Until Page Contains Element    ${NEW_USER_SIGNUP_HEADER}    timeout=10s
    Log    Successfully navigated to signup/login page

Navigate To Products Page
    [Documentation]    Navigate to products page
    Click Element    ${PRODUCTS_BUTTON}
    Wait Until Page Contains Element    ${ALL_PRODUCTS_HEADER}    timeout=10s
    Log    Successfully navigated to products page

Navigate To Contact Page
    [Documentation]    Navigate to contact page
    Click Element    ${CONTACT_US_BUTTON}
    Wait Until Page Contains Element    ${CONTACT_HEADER}    timeout=10s
    Log    Successfully navigated to contact page

Navigate To Cart Page
    [Documentation]    Navigate to cart page
    Click Element    ${CART_BUTTON}
    Wait Until Page Contains Element    ${CART_PAGE_HEADER}    timeout=10s
    Log    Successfully navigated to cart page

Generate Unique Email
    [Documentation]    Generate unique email with timestamp
    ${timestamp}=    Get Current Date    result_format=%Y%m%d_%H%M%S
    ${unique_email}=    Set Variable    testuser_${timestamp}@example.com
    [Return]    ${unique_email}

Generate Unique Name
    [Documentation]    Generate unique name with timestamp
    ${timestamp}=    Get Current Date    result_format=%Y%m%d_%H%M%S
    ${unique_name}=    Set Variable    TestUser_${timestamp}
    [Return]    ${unique_name}

Wait For Element And Click
    [Arguments]    ${locator}    ${timeout}=10s
    [Documentation]    Wait for element to be visible and click it
    Wait Until Element Is Visible    ${locator}    timeout=${timeout}
    Click Element    ${locator}

Wait For Element And Input Text
    [Arguments]    ${locator}    ${text}    ${timeout}=10s
    [Documentation]    Wait for element to be visible and input text
    Wait Until Element Is Visible    ${locator}    timeout=${timeout}
    Input Text    ${locator}    ${text}

Wait For Element And Select From List
    [Arguments]    ${locator}    ${value}    ${timeout}=10s
    [Documentation]    Wait for element to be visible and select from dropdown
    Wait Until Element Is Visible    ${locator}    timeout=${timeout}
    Select From List By Value    ${locator}    ${value}

Verify Element Contains Text
    [Arguments]    ${locator}    ${expected_text}    ${timeout}=10s
    [Documentation]    Verify element contains expected text
    Wait Until Element Is Visible    ${locator}    timeout=${timeout}
    Element Should Contain    ${locator}    ${expected_text}

Take Screenshot On Failure
    [Documentation]    Take screenshot when test fails
    Run Keyword If Test Failed    Capture Page Screenshot    filename=robot_failure_${EMPTY}.png

Handle Alert
    [Documentation]    Handle JavaScript alert dialog
    ${alert_present}=    Run Keyword And Return Status    Alert Should Be Present
    Run Keyword If    ${alert_present}    Handle Alert    action=ACCEPT

Wait For Page Load
    [Documentation]    Wait for page to fully load
    Wait Until Page Contains Element    xpath=//body    timeout=10s
    Sleep    2s 