# Test contact form functionality with reusable fixtures
# pytest tests/ui_tests/test_ui_005_contact_form.py -v --tags JIRA-UI-005 --browser=chromium --slowmo 500 --headed --html=report.html

import pytest
from playwright.sync_api import expect
from data.constants import *
from data.locators import *
import os


@pytest.mark.tags("JIRA-UI-005-001", "ui", "contact", "positive")
@pytest.mark.ui
@pytest.mark.positive
def test_contact_form_submission_with_file_upload(navigate_to_contact, contact_page, test_file):
    """
    Test Case: UI_005 - Contact Form Submission with File Upload
    Verify that contact form submission works with file upload and proper validation.
    Follows exact steps from Final Project.md specification.
    """
    
    # Step 1-5: Navigate to contact page (handled by navigate_to_contact fixture)
    # Step 6: Fill out the contact form with specific details as per Final Project.md
    contact_data = {
        "name": "Test User Contact",
        "email": "testcontact@example.com",
        "subject": "Test Subject - Automation Testing",
        "message": "This is a test message for contact form validation. Testing file upload and form submission functionality."
    }
    
    contact_page.fill_contact_form(contact_data)
    
    # Step 7: Upload a test file (create a small .txt file with test content)
    contact_page.upload_file(test_file)
    
    # Step 8: Click 'Submit' button
    contact_page.click_submit_button()
    
    # Step 9: Handle the alert dialog by clicking 'OK'
    # Set up alert handler before clicking submit
    contact_page.page.on("dialog", lambda dialog: dialog.accept())
    
    # Step 10: Verify success message 'Success! Your details have been submitted successfully.' is visible
    contact_page.verify_success_message()
    
    # Step 11: Click 'Home' button
    contact_page.click_home_button()
    
    # Step 12: Verify that user is successfully redirected to the home page
    expect(contact_page.page).to_have_url(CONSTANTS_BASE_URL)
    
    print(f"✅ UI_005 Test Completed Successfully:")
    print(f"   📝 Form Data: Submitted")
    print(f"   📎 File Upload: {test_file}")
    print(f"   ✅ Success Message: Verified")
    print(f"   🏠 Home Navigation: Successful")
    print(f"   📋 All Steps: Verified as per Final Project.md") 