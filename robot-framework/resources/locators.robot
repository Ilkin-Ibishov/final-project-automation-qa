*** Variables ***
# Navigation Locators
${SIGNUP_LOGIN_BUTTON}         xpath=//a[contains(text(),'Signup / Login')]
${PRODUCTS_BUTTON}             xpath=//a[contains(text(),'Products')]
${CONTACT_US_BUTTON}           xpath=//a[contains(text(),'Contact us')]
${CART_BUTTON}                 xpath=//a[contains(text(),'Cart')]
${HOME_BUTTON}                 xpath=//a[contains(text(),'Home')]

# Login/Signup Page Locators
${NEW_USER_SIGNUP_HEADER}      xpath=//h2[contains(text(),'New User Signup!')]
${LOGIN_ACCOUNT_HEADER}        xpath=//h2[contains(text(),'Login to your account')]
${SIGNUP_NAME_INPUT}           xpath=//input[@data-qa='signup-name']
${SIGNUP_EMAIL_INPUT}          xpath=//input[@data-qa='signup-email']
${SIGNUP_BUTTON}               xpath=//button[@data-qa='signup-button']
${LOGIN_EMAIL_INPUT}           xpath=//input[@data-qa='login-email']
${LOGIN_PASSWORD_INPUT}        xpath=//input[@data-qa='login-password']
${LOGIN_BUTTON}                xpath=//button[@data-qa='login-button']
${LOGOUT_BUTTON}               xpath=//a[contains(text(),'Logout')]

# Account Information Page Locators
${ACCOUNT_INFO_HEADER}         xpath=//h2[contains(text(),'ENTER ACCOUNT INFORMATION')]
${TITLE_MR_RADIO}              xpath=//input[@id='id_gender1']
${PASSWORD_INPUT}              xpath=//input[@id='password']
${DAY_DROPDOWN}                xpath=//select[@id='days']
${MONTH_DROPDOWN}              xpath=//select[@id='months']
${YEAR_DROPDOWN}               xpath=//select[@id='years']
${NEWSLETTER_CHECKBOX}         xpath=//input[@id='newsletter']
${SPECIAL_OFFERS_CHECKBOX}     xpath=//input[@id='optin']

# Address Information Locators
${FIRST_NAME_INPUT}            xpath=//input[@id='first_name']
${LAST_NAME_INPUT}             xpath=//input[@id='last_name']
${COMPANY_INPUT}               xpath=//input[@id='company']
${ADDRESS1_INPUT}              xpath=//input[@id='address1']
${ADDRESS2_INPUT}              xpath=//input[@id='address2']
${COUNTRY_DROPDOWN}            xpath=//select[@id='country']
${STATE_INPUT}                 xpath=//input[@id='state']
${CITY_INPUT}                  xpath=//input[@id='city']
${ZIPCODE_INPUT}               xpath=//input[@id='zipcode']
${MOBILE_NUMBER_INPUT}         xpath=//input[@id='mobile_number']
${CREATE_ACCOUNT_BUTTON}       xpath=//button[@data-qa='create-account']

# Success/Error Messages
${ACCOUNT_CREATED_HEADER}      xpath=//h2[contains(text(),'ACCOUNT CREATED!')]
${ACCOUNT_DELETED_HEADER}      xpath=//h2[contains(text(),'ACCOUNT DELETED!')]
${CONTINUE_BUTTON}             xpath=//a[@data-qa='continue-button']
${DELETE_ACCOUNT_BUTTON}       xpath=//a[contains(text(),'Delete Account')]
${LOGGED_IN_AS_TEXT}           xpath=//a[contains(text(),'Logged in as')]

# Products Page Locators
${ALL_PRODUCTS_HEADER}         xpath=//h2[contains(text(),'ALL PRODUCTS')]
${SEARCH_INPUT}                xpath=//input[@id='search_product']
${SEARCH_BUTTON}               xpath=//button[@id='submit_search']
${SEARCHED_PRODUCTS_HEADER}    xpath=//h2[contains(text(),'SEARCHED PRODUCTS')]
${PRODUCT_ITEMS}               xpath=//div[@class='product-image-wrapper']
${ADD_TO_CART_BUTTON}          xpath=//a[@data-product-id]
${VIEW_CART_BUTTON}            xpath=//a[contains(text(),'View Cart')]
${CONTINUE_SHOPPING_BUTTON}    xpath=//button[contains(text(),'Continue Shopping')]

# Cart Page Locators
${CART_PAGE_HEADER}            xpath=//h2[contains(text(),'Shopping Cart')]
${CART_PRODUCT_NAMES}          xpath=//td[@class='cart_description']//a
${CART_PRODUCT_PRICES}         xpath=//td[@class='cart_price']//p
${CART_TOTAL_PRICE}            xpath=//td[@class='cart_total']//p
${PROCEED_TO_CHECKOUT_BUTTON}  xpath=//a[@class='btn btn-default check_out']

# Contact Page Locators
${CONTACT_HEADER}              xpath=//h2[contains(text(),'GET IN TOUCH')]
${CONTACT_NAME_INPUT}          xpath=//input[@name='name']
${CONTACT_EMAIL_INPUT}         xpath=//input[@name='email']
${CONTACT_SUBJECT_INPUT}       xpath=//input[@name='subject']
${CONTACT_MESSAGE_INPUT}       xpath=//textarea[@name='message']
${CONTACT_FILE_UPLOAD}         xpath=//input[@name='upload_file']
${CONTACT_SUBMIT_BUTTON}       xpath=//input[@name='submit']
${CONTACT_SUCCESS_MESSAGE}     xpath=//div[@class='status alert alert-success']

# Home Page Locators
${HOME_PAGE_HEADER}            xpath=//h2[contains(text(),'Features Items')]
${SLIDER}                      xpath=//div[@id='slider']
${CATEGORIES_SECTION}          xpath=//div[@class='left-sidebar']
${BRANDS_SECTION}              xpath=//div[@class='brands_products'] 