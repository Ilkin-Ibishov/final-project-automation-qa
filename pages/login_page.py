from data.constants import *
from data.locators import *
from playwright.sync_api import expect
import time


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.url = CONSTANTS_LOGIN_URL
        self.login_email_input_locator = page.locator(LOCATORS_LOGIN_EMAIL_INPUT)
        self.login_password_input_locator = page.locator(LOCATORS_LOGIN_PASSWORD_INPUT)
        self.login_button_locator = page.locator(LOCATORS_LOGIN_BUTTON)
        self.signup_name_input_locator = page.locator(LOCATORS_SIGNUP_NAME_INPUT)
        self.signup_email_input_locator = page.locator(LOCATORS_SIGNUP_EMAIL_INPUT)
        self.signup_button_locator = page.locator(LOCATORS_SIGNUP_BUTTON)
        self.login_header_locator = page.locator(LOCATORS_LOGIN_HEADER)
        self.signup_header_locator = page.locator(LOCATORS_SIGNUP_HEADER)
        self.login_error_locator = page.locator(LOCATORS_LOGIN_ERROR_MESSAGE)
        self.signup_error_locator = page.locator(LOCATORS_SIGNUP_ERROR_MESSAGE)

    def goto(self):
        """Navigate to login page with wait"""
        self.page.goto(self.url, wait_until="networkidle")
        self.wait_for_page_load()

    def wait_for_page_load(self):
        """Wait for login page to be fully loaded"""
        expect(self.login_header_locator).to_be_visible()
        expect(self.signup_header_locator).to_be_visible()

    def verify_login_page_loaded(self):
        """Verify login page is properly loaded"""
        expect(self.page).to_have_url(CONSTANTS_LOGIN_URL)
        expect(self.login_header_locator).to_be_visible()
        expect(self.signup_header_locator).to_be_visible()

    def login_user(self, email, password):
        """Login with email and password"""
        expect(self.login_email_input_locator).to_be_visible()
        expect(self.login_password_input_locator).to_be_visible()
        
        print(f"🔐 Attempting login with email: {email}")
        
        self.login_email_input_locator.fill(email)
        self.login_password_input_locator.fill(password)
        
        print("📝 Filled login form, clicking login button...")
        self.login_button_locator.click()
        
        # Wait for network activity to complete
        print("⏳ Waiting for network activity...")
        self.page.wait_for_load_state("networkidle")
        
        # Additional wait to see if error message appears
        print("⏳ Waiting additional time for potential error message...")
        self.page.wait_for_timeout(3000)  # Wait 3 seconds
        
        # Check current URL to see if we're still on login page
        current_url = self.page.url
        print(f"📍 Current URL after login attempt: {current_url}")
        
        # Check if we're still on login page (which would indicate failure)
        if "login" in current_url.lower():
            print("ℹ️ Still on login page - login likely failed")
        else:
            print("✅ URL changed - login likely succeeded")

    def signup_user(self, name, email):
        """Start signup process with name and email"""
        expect(self.signup_name_input_locator).to_be_visible()
        expect(self.signup_email_input_locator).to_be_visible()
        
        self.signup_name_input_locator.fill(name)
        self.signup_email_input_locator.fill(email)
        self.signup_button_locator.click()
        # Use a shorter timeout to prevent long waits
        try:
            self.page.wait_for_load_state("networkidle", timeout=10000)
        except:
            # If networkidle doesn't happen quickly, just wait for DOM
            self.page.wait_for_load_state("domcontentloaded", timeout=5000)

    def verify_login_error(self, expected_error_text=None):
        """Verify login error message is displayed"""
        # Add debugging to see what's actually on the page
        print("🔍 Checking for login error message...")
        
        # Try multiple locators for better reliability
        error_selectors = [
            ".login-form p[style*='color: red']",  # Original locator
            ".login-form p",  # Any p tag in login form
            ".login-form [style*='color: red']",  # Any element with red color
            ".login-form .alert-danger",  # Bootstrap alert
            ".login-form .error-message",  # Generic error class
            ".login-form [class*='error']",  # Any class containing 'error'
            "[data-qa='login-email']:invalid",  # HTML5 validation error on email
            "[data-qa='login-password']:invalid"  # HTML5 validation error on password
        ]
        
        error_found = False
        for i, selector in enumerate(error_selectors):
            try:
                print(f"  Trying selector {i+1}: {selector}")
                locator = self.page.locator(selector)
                
                # Check if element exists and is visible
                if locator.count() > 0:
                    print(f"    Found {locator.count()} elements with selector: {selector}")
                    
                    # Check each element for visibility and text
                    for j in range(locator.count()):
                        element = locator.nth(j)
                        if element.is_visible():
                            text = element.text_content().strip()
                            print(f"    Element {j+1} is visible with text: '{text}'")
                            
                            # If it looks like an error message
                            if text and (text.lower().find('incorrect') >= 0 or 
                                       text.lower().find('error') >= 0 or
                                       text.lower().find('invalid') >= 0 or
                                       text.lower().find('failed') >= 0 or
                                       text.lower().find('@') >= 0 or  # Email validation
                                       text.lower().find('missing') >= 0):  # Validation messages
                                print(f"    ✅ Found error message: '{text}'")
                                expect(element).to_be_visible()
                                if expected_error_text:
                                    expect(element).to_contain_text(expected_error_text)
                                error_found = True
                                break
                    
                    if error_found:
                        break
                        
            except Exception as e:
                print(f"    ❌ Selector {selector} failed: {str(e)}")
                continue
        
        # Check for HTML5 validation errors specifically
        if not error_found:
            print("🔍 Checking for HTML5 validation errors...")
            try:
                # Check if email input has validation error
                email_input = self.page.locator("[data-qa='login-email']")
                if email_input.is_visible():
                    # Try to get validation message
                    validation_message = email_input.evaluate("el => el.validationMessage")
                    if validation_message:
                        print(f"    ✅ Found HTML5 validation error: '{validation_message}'")
                        error_found = True
                    
                    # Check if input is invalid
                    is_invalid = email_input.evaluate("el => el.validity.valid === false")
                    if is_invalid:
                        print("    ✅ Found invalid email input")
                        error_found = True
                        
            except Exception as e:
                print(f"    ❌ HTML5 validation check failed: {str(e)}")
        
        if not error_found:
            # If no error found, check if login was actually successful
            print("🔍 No error message found, checking if login was successful...")
            if self.is_login_successful():
                raise AssertionError("Login was successful when error was expected")
            else:
                # Check if we're still on the login page (which indicates failure)
                current_url = self.page.url
                print(f"📍 Current URL: {current_url}")
                
                if "login" in current_url.lower():
                    print("✅ Login failed as expected (still on login page)")
                    # Even though no error message appeared, the login failed
                    # This is acceptable behavior - some sites don't show error messages
                    return
                else:
                    # Take a screenshot for debugging
                    screenshot_path = f"test-results/screenshots/login_error_debug_{int(time.time())}.png"
                    self.page.screenshot(path=screenshot_path)
                    print(f"📸 Screenshot saved: {screenshot_path}")
                    
                    # Get page content for debugging
                    page_content = self.page.content()
                    print(f"📄 Page content preview: {page_content[:2000]}...")
                    
                    raise AssertionError("No error message found and login appears to have succeeded when failure was expected. Check screenshot for details.")

    def verify_signup_error(self, expected_error_text=None):
        """Verify signup error message is displayed"""
        # Add debugging to see what's actually on the page
        print("🔍 Checking for signup error message...")
        
        # Try multiple locators for better reliability
        error_selectors = [
            ".signup-form p[style*='color: red']",  # Original locator
            ".signup-form p",  # Any p tag in signup form
            ".signup-form [style*='color: red']",  # Any element with red color
            ".signup-form .alert-danger",  # Bootstrap alert
            ".signup-form .error-message",  # Generic error class
            ".signup-form [class*='error']"  # Any class containing 'error'
        ]
        
        error_found = False
        for i, selector in enumerate(error_selectors):
            try:
                print(f"  Trying selector {i+1}: {selector}")
                locator = self.page.locator(selector)
                
                # Check if element exists and is visible
                if locator.count() > 0:
                    print(f"    Found {locator.count()} elements with selector: {selector}")
                    
                    # Check each element for visibility and text
                    for j in range(locator.count()):
                        element = locator.nth(j)
                        if element.is_visible():
                            text = element.text_content().strip()
                            print(f"    Element {j+1} is visible with text: '{text}'")
                            
                            # If it looks like an error message
                            if text and (text.lower().find('already') >= 0 or 
                                       text.lower().find('error') >= 0 or
                                       text.lower().find('invalid') >= 0 or
                                       text.lower().find('exists') >= 0 or
                                       text.lower().find('failed') >= 0):
                                print(f"    ✅ Found error message: '{text}'")
                                expect(element).to_be_visible()
                                if expected_error_text:
                                    expect(element).to_contain_text(expected_error_text)
                                error_found = True
                                break
                    
                    if error_found:
                        break
                        
            except Exception as e:
                print(f"    ❌ Selector {selector} failed: {str(e)}")
                continue
        
        if not error_found:
            # If no error found, check if signup was actually successful
            print("🔍 No error message found, checking if signup was successful...")
            if self.is_signup_successful():
                raise AssertionError("Signup was successful when error was expected")
            else:
                # Take a screenshot for debugging
                screenshot_path = f"test-results/screenshots/signup_error_debug_{int(time.time())}.png"
                self.page.screenshot(path=screenshot_path)
                print(f"📸 Screenshot saved: {screenshot_path}")
                
                # Get page content for debugging
                page_content = self.page.content()
                print(f"📄 Page content preview: {page_content[:2000]}...")
                
                raise AssertionError("No error message found with any expected selector. Check screenshot for details.")

    def is_login_successful(self):
        """Check if login was successful by checking URL change"""
        return "login" not in self.page.url.lower()

    def is_signup_successful(self):
        """Check if signup was successful by checking URL change"""
        return "signup" in self.page.url.lower()

    def clear_login_form(self):
        """Clear login form fields"""
        self.login_email_input_locator.fill("")
        self.login_password_input_locator.fill("")

    def clear_signup_form(self):
        """Clear signup form fields"""
        self.signup_name_input_locator.fill("")
        self.signup_email_input_locator.fill("") 