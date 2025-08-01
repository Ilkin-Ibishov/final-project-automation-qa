"""Signup Account Information Page object for automationexercise.com."""

from data.constants import *
from data.locators import *
from playwright.sync_api import expect


class SignupPage:
    def __init__(self, page):
        self.page = page
        self.title_locator = page.locator(LOCATORS_ACCOUNT_INFO_HEADER)
        self.title_mr_locator = page.locator(LOCATORS_TITLE_MR)
        self.password_input_locator = page.locator(LOCATORS_PASSWORD_INPUT)
        self.day_dropdown_locator = page.locator(LOCATORS_DAY_DROPDOWN)
        self.month_dropdown_locator = page.locator(LOCATORS_MONTH_DROPDOWN)
        self.year_dropdown_locator = page.locator(LOCATORS_YEAR_DROPDOWN)
        self.newsletter_checkbox_locator = page.locator(LOCATORS_NEWSLETTER_CHECKBOX)
        self.special_offers_checkbox_locator = page.locator(LOCATORS_SPECIAL_OFFERS_CHECKBOX)
        self.first_name_input_locator = page.locator(LOCATORS_FIRST_NAME_INPUT)
        self.last_name_input_locator = page.locator(LOCATORS_LAST_NAME_INPUT)
        self.company_input_locator = page.locator(LOCATORS_COMPANY_INPUT)
        self.address1_input_locator = page.locator(LOCATORS_ADDRESS1_INPUT)
        self.address2_input_locator = page.locator(LOCATORS_ADDRESS2_INPUT)
        self.country_dropdown_locator = page.locator(LOCATORS_COUNTRY_DROPDOWN)
        self.state_input_locator = page.locator(LOCATORS_STATE_INPUT)
        self.city_input_locator = page.locator(LOCATORS_CITY_INPUT)
        self.zipcode_input_locator = page.locator(LOCATORS_ZIPCODE_INPUT)
        self.mobile_input_locator = page.locator(LOCATORS_MOBILE_NUMBER_INPUT)
        self.create_account_button_locator = page.locator(LOCATORS_CREATE_ACCOUNT_BUTTON)
        self.account_created_header_locator = page.locator(LOCATORS_ACCOUNT_CREATED_HEADER)
        self.continue_button_locator = page.locator(LOCATORS_CONTINUE_BUTTON)

    def verify_signup_page_loaded(self):
        """Verify account information page is loaded"""
        expect(self.title_locator).to_be_visible()
        expect(self.title_locator).to_have_text(CONSTANTS_SIGNUP_PAGE_TITLE)

    def fill_account_details(self, password=None):
        """Fill account information with optional custom password"""
        # Wait for form to be visible
        expect(self.title_mr_locator).to_be_visible()
        
        # Select title
        self.title_mr_locator.click()
        
        # Fill password
        password_to_use = password or CONSTANTS_TEST_PASSWORD
        self.password_input_locator.fill(password_to_use)
        
        # Select date of birth
        self.day_dropdown_locator.select_option("15")
        self.month_dropdown_locator.select_option("January")
        self.year_dropdown_locator.select_option("1990")
        
        # Check newsletter and special offers
        if not self.newsletter_checkbox_locator.is_checked():
            self.newsletter_checkbox_locator.check()
        if not self.special_offers_checkbox_locator.is_checked():
            self.special_offers_checkbox_locator.check()

    def fill_account_information(self, password=None, birth_day="15", birth_month="January", birth_year="1990"):
        """Fill account information with detailed parameters"""
        # Wait for form to be visible
        expect(self.title_mr_locator).to_be_visible()
        
        # Select title
        self.title_mr_locator.click()
        
        # Fill password
        password_to_use = password or CONSTANTS_TEST_PASSWORD
        self.password_input_locator.fill(password_to_use)
        
        # Select date of birth with custom parameters
        self.day_dropdown_locator.select_option(birth_day)
        self.month_dropdown_locator.select_option(birth_month)
        self.year_dropdown_locator.select_option(birth_year)
        
        # Check newsletter and special offers
        if not self.newsletter_checkbox_locator.is_checked():
            self.newsletter_checkbox_locator.check()
        if not self.special_offers_checkbox_locator.is_checked():
            self.special_offers_checkbox_locator.check()

    def fill_address_details(self, custom_data=None):
        """Fill address information with optional custom data"""
        # Use custom data if provided, otherwise use constants
        first_name = custom_data.get('first_name', CONSTANTS_TEST_FIRST_NAME) if custom_data else CONSTANTS_TEST_FIRST_NAME
        last_name = custom_data.get('last_name', CONSTANTS_TEST_LAST_NAME) if custom_data else CONSTANTS_TEST_LAST_NAME
        company = custom_data.get('company', CONSTANTS_TEST_COMPANY) if custom_data else CONSTANTS_TEST_COMPANY
        address1 = custom_data.get('address', CONSTANTS_TEST_ADDRESS) if custom_data else CONSTANTS_TEST_ADDRESS
        country = custom_data.get('country', CONSTANTS_TEST_COUNTRY) if custom_data else CONSTANTS_TEST_COUNTRY
        state = custom_data.get('state', CONSTANTS_TEST_STATE) if custom_data else CONSTANTS_TEST_STATE
        city = custom_data.get('city', CONSTANTS_TEST_CITY) if custom_data else CONSTANTS_TEST_CITY
        zipcode = custom_data.get('zipcode', CONSTANTS_TEST_ZIPCODE) if custom_data else CONSTANTS_TEST_ZIPCODE
        mobile = custom_data.get('mobile', CONSTANTS_TEST_MOBILE) if custom_data else CONSTANTS_TEST_MOBILE
        
        # Fill address fields
        self.first_name_input_locator.fill(first_name)
        self.last_name_input_locator.fill(last_name)
        self.company_input_locator.fill(company)
        self.address1_input_locator.fill(address1)
        
        # Fill address2 if provided
        if custom_data and custom_data.get('address2'):
            self.address2_input_locator.fill(custom_data['address2'])
        
        # Select country and fill other fields
        self.country_dropdown_locator.select_option(country)
        self.state_input_locator.fill(state)
        self.city_input_locator.fill(city)
        self.zipcode_input_locator.fill(zipcode)
        self.mobile_input_locator.fill(mobile)

    def create_account(self):
        """Click create account button with wait"""
        expect(self.create_account_button_locator).to_be_visible()
        self.create_account_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def verify_account_created(self):
        """Verify account created successfully"""
        expect(self.account_created_header_locator).to_be_visible()
        expect(self.account_created_header_locator).to_have_text(CONSTANTS_ACCOUNT_CREATED_MESSAGE)

    def click_continue(self):
        """Click continue button with wait"""
        expect(self.continue_button_locator).to_be_visible()
        self.continue_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def complete_registration(self, user_data=None, password=None):
        """Complete full registration process"""
        self.verify_signup_page_loaded()
        self.fill_account_details(password)
        self.fill_address_details(user_data)
        self.create_account()
        self.verify_account_created()
        self.click_continue() 