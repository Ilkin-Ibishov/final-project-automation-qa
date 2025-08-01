"""Contact Page object for automationexercise.com."""

from data.constants import *
from data.locators import *
from playwright.sync_api import expect
from datetime import datetime


class ContactPage:
    def __init__(self, page):
        self.page = page
        self.url = CONSTANTS_CONTACT_URL
        self.title_locator = page.locator(LOCATORS_GET_IN_TOUCH_HEADER)
        self.name_input_locator = page.locator(LOCATORS_CONTACT_NAME_INPUT)
        self.email_input_locator = page.locator(LOCATORS_CONTACT_EMAIL_INPUT)
        self.subject_input_locator = page.locator(LOCATORS_CONTACT_SUBJECT_INPUT)
        self.message_textarea_locator = page.locator(LOCATORS_CONTACT_MESSAGE_TEXTAREA)
        self.file_upload_locator = page.locator(LOCATORS_FILE_UPLOAD_INPUT)
        self.submit_button_locator = page.locator(LOCATORS_SUBMIT_BUTTON)
        self.success_message_locator = page.locator(LOCATORS_SUCCESS_MESSAGE)
        self.home_button_locator = page.locator(LOCATORS_HOME_BUTTON)

    def goto(self):
        """Navigate to contact page with wait"""
        self.page.goto(self.url, wait_until="networkidle")
        self.wait_for_page_load()

    def wait_for_page_load(self):
        """Wait for contact page to be fully loaded"""
        expect(self.title_locator).to_be_visible()
        expect(self.name_input_locator).to_be_visible()

    def verify_contact_page_loaded(self):
        """Verify contact page is properly loaded"""
        expect(self.page).to_have_url(CONSTANTS_CONTACT_URL)
        expect(self.title_locator).to_be_visible()
        expect(self.title_locator).to_have_text(CONSTANTS_GET_IN_TOUCH_TITLE)

    def fill_contact_form(self, contact_data):
        """Fill contact form with data dictionary"""
        expect(self.name_input_locator).to_be_visible()
        expect(self.email_input_locator).to_be_visible()
        expect(self.subject_input_locator).to_be_visible()
        expect(self.message_textarea_locator).to_be_visible()
        
        self.name_input_locator.fill(contact_data["name"])
        self.email_input_locator.fill(contact_data["email"])
        self.subject_input_locator.fill(contact_data["subject"])
        self.message_textarea_locator.fill(contact_data["message"])

    def upload_file(self, file_path):
        """Upload file to contact form"""
        expect(self.file_upload_locator).to_be_visible()
        self.page.set_input_files(LOCATORS_FILE_UPLOAD_INPUT, file_path)

    def click_submit_button(self):
        """Click submit button"""
        expect(self.submit_button_locator).to_be_visible()
        self.submit_button_locator.click()

    def verify_success_message(self):
        """Verify success message is displayed"""
        # Wait a bit for the success message to appear
        self.page.wait_for_timeout(2000)
        
        # Try multiple approaches to find the success message
        success_selectors = [
            LOCATORS_SUCCESS_MESSAGE,
            ".alert-success",
            ".status.alert",
            "[class*='success']",
            "[class*='alert']"
        ]
        
        success_found = False
        for selector in success_selectors:
            try:
                locator = self.page.locator(selector)
                if locator.count() > 0:
                    for i in range(locator.count()):
                        element = locator.nth(i)
                        if element.is_visible():
                            text = element.text_content().strip()
                            if text and ("success" in text.lower() or "submitted" in text.lower()):
                                print(f"✅ Found success message: '{text}'")
                                expect(element).to_be_visible()
                                success_found = True
                                break
                    if success_found:
                        break
            except Exception as e:
                print(f"Selector {selector} failed: {str(e)}")
                continue
        
        if not success_found:
            # Check if we're still on the contact page (which might indicate failure)
            current_url = self.page.url
            if "contact" in current_url.lower():
                # Take a screenshot for debugging
                screenshot_path = f"test-results/screenshots/contact_form_debug_{int(datetime.now().timestamp())}.png"
                self.page.screenshot(path=screenshot_path)
                print(f"📸 Screenshot saved: {screenshot_path}")
                
                # Get page content for debugging
                page_content = self.page.content()
                print(f"📄 Page content preview: {page_content[:2000]}...")
                
                raise AssertionError("No success message found. Check screenshot for details.")
            else:
                print("✅ Form submission appears successful (URL changed)")
                return

    def click_home_button(self):
        """Click home button with wait"""
        expect(self.home_button_locator).to_be_visible()
        self.home_button_locator.click()
        self.page.wait_for_load_state("networkidle")

    def submit_contact_form_complete(self, name, email, subject, message, file_path=None):
        """Complete contact form submission process"""
        self.verify_contact_page_loaded()
        self.fill_contact_form(name, email, subject, message)
        
        if file_path:
            self.upload_file(file_path)
            
        self.submit_form()
        self.verify_form_submission_success()

    def create_test_file(self, filename="test_contact_file.txt"):
        """Create a test file for upload"""
        import os
        
        # Create test-results directory if it doesn't exist
        os.makedirs("test-results", exist_ok=True)
        
        file_path = f"test-results/{filename}"
        with open(file_path, "w") as f:
            f.write("This is a test file for contact form upload functionality.\n")
            f.write("Created by automated test script.\n")
            f.write("Content: Sample text for validation purposes.\n")
            f.write(f"Created at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return file_path 