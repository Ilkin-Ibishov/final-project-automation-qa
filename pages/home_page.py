from data.constants import *
from data.locators import *
from playwright.sync_api import expect


class HomePage:
    def __init__(self, page):
        self.page = page
        self.url = CONSTANTS_BASE_URL
        self.logo_locator = page.locator(LOCATORS_HOME_LOGO)
        self.signup_login_button_locator = page.locator(LOCATORS_SIGNUP_LOGIN_BUTTON)
        self.products_button_locator = page.locator(LOCATORS_PRODUCTS_BUTTON)
        self.cart_button_locator = page.locator(LOCATORS_CART_BUTTON)
        self.contact_us_button_locator = page.locator(LOCATORS_CONTACT_US_BUTTON)
        self.logout_button_locator = page.locator(LOCATORS_LOGOUT_BUTTON)
        self.delete_account_button_locator = page.locator(LOCATORS_DELETE_ACCOUNT_BUTTON)
        self.logged_in_user_locator = page.locator(LOCATORS_LOGGED_IN_USER)
        self.features_section_locator = page.locator(LOCATORS_FEATURES_SECTION)
        self.account_deleted_header_locator = page.locator(LOCATORS_ACCOUNT_DELETED_HEADER)

    def goto(self):
        """Navigate to home page with proper wait"""
        self.page.goto(self.url, wait_until="networkidle", timeout=90000)  # Increased timeout to 90 seconds
        self.wait_for_page_load()

    def wait_for_page_load(self):
        """Wait for home page to be fully loaded"""
        expect(self.logo_locator).to_be_visible()
        expect(self.features_section_locator).to_be_visible()

    def verify_home_page_loaded(self):
        """Verify home page is properly loaded"""
        expect(self.page).to_have_url(CONSTANTS_BASE_URL)
        expect(self.logo_locator).to_be_visible()
        expect(self.features_section_locator).to_be_visible()

    def click_signup_login(self):
        """Click signup/login button with wait"""
        expect(self.signup_login_button_locator).to_be_visible()
        self.signup_login_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def click_products(self):
        """Click products button with wait"""
        expect(self.products_button_locator).to_be_visible()
        self.products_button_locator.click()
        self.page.wait_for_load_state("networkidle", timeout=90000)  # Increased timeout to 90 seconds

    def click_cart(self):
        """Click cart button with wait"""
        expect(self.cart_button_locator).to_be_visible()
        self.cart_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def click_contact_us(self):
        """Click contact us button with wait"""
        expect(self.contact_us_button_locator).to_be_visible()
        self.contact_us_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def click_logout(self):
        """Click logout button with wait"""
        expect(self.logout_button_locator).to_be_visible()
        self.logout_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def click_delete_account(self):
        """Click delete account button with wait"""
        expect(self.delete_account_button_locator).to_be_visible()
        self.delete_account_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def verify_user_logged_in(self, username):
        """Verify user is logged in with specific username"""
        expect(self.logged_in_user_locator).to_be_visible()
        expect(self.logged_in_user_locator).to_contain_text(username)

    def verify_user_logged_out(self):
        """Verify user is logged out"""
        expect(self.signup_login_button_locator).to_be_visible()
        expect(self.logged_in_user_locator).not_to_be_visible()

    def is_user_logged_in(self):
        """Check if user is currently logged in"""
        return self.logged_in_user_locator.is_visible()

    def get_logged_in_username(self):
        """Get the logged in username"""
        if self.is_user_logged_in():
            full_text = self.logged_in_user_locator.text_content()
            return full_text.replace("Logged in as ", "").strip()
        return None

    def verify_account_deleted(self):
        """Verify account deleted message is displayed"""
        expect(self.account_deleted_header_locator).to_be_visible()
        expect(self.account_deleted_header_locator).to_have_text(CONSTANTS_ACCOUNT_DELETED_MESSAGE)

    def click_continue_after_deletion(self):
        """Click continue button after account deletion"""
        expect(self.page.locator(LOCATORS_CONTINUE_BUTTON)).to_be_visible()
        self.page.locator(LOCATORS_CONTINUE_BUTTON).click()
        self.page.wait_for_load_state("networkidle")

    def click_home(self):
        """Click home/logo to navigate back to home page"""
        expect(self.logo_locator).to_be_visible()
        self.logo_locator.click()
        self.page.wait_for_load_state("networkidle") 