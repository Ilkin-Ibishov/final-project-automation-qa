# Home page elements
LOCATORS_HOME_LOGO = ".logo img"
LOCATORS_SIGNUP_LOGIN_BUTTON = "a[href='/login']"
LOCATORS_PRODUCTS_BUTTON = "a[href='/products']"
LOCATORS_CART_BUTTON = "a[href='/view_cart']:first"  # Use first match to avoid duplicate elements
LOCATORS_CONTACT_US_BUTTON = "a[href='/contact_us']"
LOCATORS_LOGOUT_BUTTON = "a[href='/logout']"
LOCATORS_DELETE_ACCOUNT_BUTTON = "a[href='/delete_account']"
LOCATORS_LOGGED_IN_USER = "a:has-text('Logged in as')"
LOCATORS_FEATURES_SECTION = ".features_items"

# Login/Signup page elements
LOCATORS_LOGIN_SECTION = ".login-form"
LOCATORS_LOGIN_HEADER = "h2:has-text('Login to your account')"
LOCATORS_LOGIN_EMAIL_INPUT = "[data-qa='login-email']"
LOCATORS_LOGIN_PASSWORD_INPUT = "[data-qa='login-password']"
LOCATORS_LOGIN_BUTTON = "[data-qa='login-button']"
LOCATORS_LOGIN_ERROR_MESSAGE = ".login-form p[style*='color: red']"
LOCATORS_LOGIN_VALIDATION_ERROR = "[data-qa='login-email']:invalid"  # HTML5 validation error
LOCATORS_LOGIN_EMAIL_VALIDATION = "[data-qa='login-email']:invalid"  # Email validation error

LOCATORS_SIGNUP_SECTION = ".signup-form"
LOCATORS_SIGNUP_HEADER = "h2:has-text('New User Signup!')"
LOCATORS_SIGNUP_NAME_INPUT = "[data-qa='signup-name']"
LOCATORS_SIGNUP_EMAIL_INPUT = "[data-qa='signup-email']"
LOCATORS_SIGNUP_BUTTON = "[data-qa='signup-button']"
LOCATORS_SIGNUP_ERROR_MESSAGE = ".signup-form p[style*='color: red']"

# Account information page elements
LOCATORS_ACCOUNT_INFO_HEADER = "h2.title.text-center:has-text('Enter Account Information') b"
LOCATORS_TITLE_MR = "#id_gender1"
LOCATORS_TITLE_MRS = "#id_gender2"
LOCATORS_PASSWORD_INPUT = "#password"
LOCATORS_DAY_DROPDOWN = "#days"
LOCATORS_MONTH_DROPDOWN = "#months"
LOCATORS_YEAR_DROPDOWN = "#years"
LOCATORS_NEWSLETTER_CHECKBOX = "#newsletter"
LOCATORS_SPECIAL_OFFERS_CHECKBOX = "#optin"

LOCATORS_FIRST_NAME_INPUT = "#first_name"
LOCATORS_LAST_NAME_INPUT = "#last_name"
LOCATORS_COMPANY_INPUT = "#company"
LOCATORS_ADDRESS1_INPUT = "#address1"
LOCATORS_ADDRESS2_INPUT = "#address2"
LOCATORS_COUNTRY_DROPDOWN = "#country"
LOCATORS_STATE_INPUT = "#state"
LOCATORS_CITY_INPUT = "#city"
LOCATORS_ZIPCODE_INPUT = "#zipcode"
LOCATORS_MOBILE_NUMBER_INPUT = "#mobile_number"

LOCATORS_CREATE_ACCOUNT_BUTTON = "[data-qa='create-account']"
LOCATORS_ACCOUNT_CREATED_HEADER = "h2[data-qa='account-created'] b"
LOCATORS_CONTINUE_BUTTON = "[data-qa='continue-button']"
LOCATORS_ACCOUNT_DELETED_HEADER = "h2[data-qa='account-deleted'] b"

# Products page elements
LOCATORS_ALL_PRODUCTS_HEADER = "h2.title.text-center"
LOCATORS_PRODUCTS_LIST = ".features_items"
LOCATORS_PRODUCT_ITEMS = ".product-image-wrapper"
LOCATORS_PRODUCT_NAME = ".productinfo p"  # Product names are usually in p tags
LOCATORS_PRODUCT_PRICE = ".productinfo h2"  # Prices are in h2 tags
LOCATORS_ADD_TO_CART_BUTTON = ".overlay-content .add-to-cart"  # Use overlay version on hover
LOCATORS_VIEW_PRODUCT_BUTTON = ".choose a"

LOCATORS_SEARCH_INPUT = "#search_product"
LOCATORS_SEARCH_BUTTON = "#submit_search"
LOCATORS_SEARCH_RESULTS_HEADER = "h2.title.text-center"
LOCATORS_SEARCHED_PRODUCTS_HEADER = "h2.title.text-center"  # Header for searched products

LOCATORS_PRODUCT_DETAIL_NAME = ".product-information h2"
LOCATORS_PRODUCT_DETAIL_PRICE = ".product-information span span"

# Cart modal elements
LOCATORS_CART_MODAL = "#cartModal .modal-content"
LOCATORS_CONTINUE_SHOPPING_BUTTON = ".btn.btn-success.close-modal"
LOCATORS_VIEW_CART_BUTTON = "#cartModal a[href='/view_cart']"  # View cart button in modal

# Cart page elements
LOCATORS_CART_INFO_TABLE = "#cart_info_table"
LOCATORS_CART_ITEMS = ".cart_info tbody tr"
LOCATORS_CART_PRODUCT_NAME = ".cart_description h4"
LOCATORS_CART_PRODUCT_PRICE = ".cart_price p"
LOCATORS_CART_PRODUCT_QUANTITY = ".cart_quantity button"
LOCATORS_CART_PRODUCT_TOTAL = ".cart_total p"
LOCATORS_CART_TOTAL_PRICE = ".cart_total_price"  # Total price display
LOCATORS_DELETE_PRODUCT_BUTTON = ".cart_quantity_delete"
LOCATORS_PROCEED_CHECKOUT_BUTTON = ".btn-default.check_out"
LOCATORS_CHECKOUT_MODAL = "#checkoutModal"

# Contact page elements
LOCATORS_GET_IN_TOUCH_HEADER = "h2:has-text('Get In Touch')"
LOCATORS_CONTACT_NAME_INPUT = "[data-qa='name']"
LOCATORS_CONTACT_EMAIL_INPUT = "[data-qa='email']"
LOCATORS_CONTACT_SUBJECT_INPUT = "[data-qa='subject']"
LOCATORS_CONTACT_MESSAGE_TEXTAREA = "[data-qa='message']"
LOCATORS_FILE_UPLOAD_INPUT = "input[name='upload_file']"
LOCATORS_SUBMIT_BUTTON = "[data-qa='submit-button']"
LOCATORS_SUCCESS_MESSAGE = ".status.alert.alert-success"
LOCATORS_HOME_BUTTON = ".btn.btn-success"

# Brand filters
LOCATORS_BRANDS_LIST = ".brands_products .brands-name"
LOCATORS_BRAND_LINK = ".brands-name li a" 