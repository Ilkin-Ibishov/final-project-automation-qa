*** Settings ***
Documentation     Simple test to verify Robot Framework setup
Library           Collections
Library           DateTime

*** Test Cases ***
Simple Variable Test
    [Documentation]    Test basic variable operations
    ${name}=    Set Variable    Test User
    ${email}=    Set Variable    test@example.com
    Should Be Equal    ${name}    Test User
    Should Be Equal    ${email}    test@example.com
    Log    Variables work correctly

Simple List Test
    [Documentation]    Test list operations
    @{products}=    Create List    Product1    Product2    Product3
    ${count}=    Get Length    ${products}
    Should Be Equal As Numbers    ${count}    3
    Log    List operations work correctly

Simple Dictionary Test
    [Documentation]    Test dictionary operations
    &{user}=    Create Dictionary    name=John    email=john@example.com    age=30
    Dictionary Should Contain Key    ${user}    name
    Dictionary Should Contain Key    ${user}    email
    Dictionary Should Contain Key    ${user}    age
    Log    Dictionary operations work correctly

Simple Math Test
    [Documentation]    Test mathematical operations
    ${result}=    Evaluate    2 + 2
    Should Be Equal As Numbers    ${result}    4
    ${multiply}=    Evaluate    5 * 3
    Should Be Equal As Numbers    ${multiply}    15
    Log    Mathematical operations work correctly

Simple String Test
    [Documentation]    Test string operations
    ${text}=    Set Variable    Hello World
    Should Contain    ${text}    Hello
    Should Contain    ${text}    World
    ${upper}=    Evaluate    '${text}'.upper()
    Should Be Equal    ${upper}    HELLO WORLD
    Log    String operations work correctly 