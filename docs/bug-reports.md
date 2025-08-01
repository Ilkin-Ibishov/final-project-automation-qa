# Bug Reports Documentation

**Project:** QA Automation Final Project  
**Application:** https://automationexercise.com  
**Date:** August 1, 2025  
**Tester:** Ilkin Ibishov  

## Overview

This document contains detailed bug reports for issues discovered during comprehensive testing of the AutomationExercise.com e-commerce application. These bugs were identified during UI automation, API testing, and combined testing scenarios.

## Bug Report Template

Each bug report follows this structure:
- **Bug ID:** Unique identifier
- **Title:** Brief description
- **Severity:** Critical/High/Medium/Low
- **Priority:** P1/P2/P3/P4
- **Environment:** Test environment details
- **Steps to Reproduce:** Detailed reproduction steps
- **Expected Result:** What should happen
- **Actual Result:** What actually happens
- **Screenshots/Logs:** Evidence (if applicable)
- **Additional Notes:** Additional context

---

## Bug Report #1: API-001

**Bug ID:** API-001  
**Title:** API Returns 200 OK for Invalid User Registration Data  
**Severity:** High  
**Priority:** P1  
**Environment:** Production API (https://automationexercise.com/api/createAccount)  

### Steps to Reproduce:
1. Send POST request to `/api/createAccount` with invalid data:
   - Empty email field
   - Invalid email format
   - Missing required fields
2. Observe response status code

### Expected Result:
- API should return 400 (Bad Request) or 422 (Unprocessable Entity) for invalid data
- Response should contain validation error messages

### Actual Result:
- API returns 200 OK status code for invalid data
- No validation errors are returned
- Invalid accounts appear to be "created" successfully

### Evidence:
```json
POST /api/createAccount
{
  "name": "",
  "email": "",
  "password": ""
}
Response: 200 OK
```

### Impact:
- Data integrity issues
- Invalid user accounts in database
- Security vulnerabilities
- Poor user experience

### Additional Notes:
This is a critical API bug that affects data validation and security. The API should implement proper input validation and return appropriate error status codes.

---

## Bug Report #2: API-002

**Bug ID:** API-002  
**Title:** API Returns 200 OK for Non-existent User Details  
**Severity:** Medium  
**Priority:** P2  
**Environment:** Production API (https://automationexercise.com/api/getUserDetailByEmail)  

### Steps to Reproduce:
1. Send GET request to `/api/getUserDetailByEmail` with non-existent email
2. Observe response status code and content

### Expected Result:
- API should return 404 (Not Found) for non-existent users
- Response should indicate user not found

### Actual Result:
- API returns 200 OK status code
- Response contains empty or invalid data structure
- No clear indication that user doesn't exist

### Evidence:
```json
GET /api/getUserDetailByEmail?email=nonexistent@example.com
Response: 200 OK
Content: Empty or malformed response
```

### Impact:
- Confusing API behavior
- Difficult error handling for client applications
- Inconsistent with REST API standards

### Additional Notes:
This violates REST API conventions where 404 should be returned for non-existent resources.

---

## Bug Report #3: API-003

**Bug ID:** API-003  
**Title:** DELETE Account API Does Not Actually Delete Accounts  
**Severity:** Critical  
**Priority:** P1  
**Environment:** Production API (https://automationexercise.com/api/deleteAccount)  

### Steps to Reproduce:
1. Create a test account via API
2. Send DELETE request to `/api/deleteAccount` with valid credentials
3. Verify account deletion by attempting to retrieve user details
4. Observe that account still exists

### Expected Result:
- API should return 200 OK for successful deletion
- Account should be permanently removed from database
- Subsequent GET requests should return 404

### Actual Result:
- API returns 200 OK
- Account remains in database
- GET requests still return user data after "deletion"

### Evidence:
```json
DELETE /api/deleteAccount
{
  "email": "test@example.com",
  "password": "password123"
}
Response: 200 OK

GET /api/getUserDetailByEmail?email=test@example.com
Response: 200 OK (user still exists)
```

### Impact:
- Data privacy violations
- Security vulnerabilities
- Non-compliance with data protection regulations
- Misleading API behavior

### Additional Notes:
This is a critical security issue that could lead to data privacy violations and compliance issues.

---

## Bug Report #4: API-004

**Bug ID:** API-004  
**Title:** API Returns HTML-Wrapped JSON Responses  
**Severity:** Medium  
**Priority:** P2  
**Environment:** Production API (https://automationexercise.com/api/productsList)  

### Steps to Reproduce:
1. Send GET request to `/api/productsList`
2. Check response Content-Type header
3. Parse response body

### Expected Result:
- Content-Type should be `application/json`
- Response should be pure JSON format
- Easy to parse with standard JSON libraries

### Actual Result:
- Content-Type is `text/html; charset=utf-8`
- Response is HTML with JSON embedded in `<pre>` tags
- Requires additional parsing to extract JSON data

### Evidence:
```html
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8

<html>
<body>
<pre>{"products":[...]}</pre>
</body>
</html>
```

### Impact:
- Increased parsing complexity
- Potential parsing errors
- Inconsistent API behavior
- Poor developer experience

### Additional Notes:
This makes the API harder to consume and violates REST API best practices.

---

## Bug Report #5: UI-001

**Bug ID:** UI-001  
**Title:** Inconsistent Error Message Display in Registration Form  
**Severity:** Medium  
**Priority:** P3  
**Environment:** Production UI (https://automationexercise.com)  

### Steps to Reproduce:
1. Navigate to registration page
2. Submit form with invalid data (empty fields, invalid email)
3. Observe error message behavior

### Expected Result:
- Clear error messages should be displayed for validation failures
- Error messages should be visible and informative
- Form should not proceed with invalid data

### Actual Result:
- Error messages are inconsistent or missing
- Form sometimes proceeds despite invalid data
- No clear feedback to users about validation failures

### Impact:
- Poor user experience
- Confusion about form requirements
- Potential data quality issues

### Additional Notes:
This affects user experience and could lead to incomplete or invalid user registrations.

---

## Bug Report #6: UI-002

**Bug ID:** UI-002  
**Title:** Cart Persistence Issues After Login  
**Severity:** Medium  
**Priority:** P2  
**Environment:** Production UI (https://automationexercise.com)  

### Steps to Reproduce:
1. Add products to cart while not logged in
2. Login with valid credentials
3. Navigate to cart page
4. Observe cart contents

### Expected Result:
- Cart contents should persist after login
- Products added before login should remain in cart
- Seamless shopping experience

### Actual Result:
- Cart contents may be lost after login
- Inconsistent cart persistence behavior
- Poor user experience for guest shoppers

### Impact:
- Lost sales opportunities
- Poor user experience
- Inconsistent shopping cart behavior

### Additional Notes:
This affects the core e-commerce functionality and could impact conversion rates.

---

## Bug Report #7: UI-003

**Bug ID:** UI-003  
**Title:** Product Search Results Inconsistency  
**Severity:** Low  
**Priority:** P3  
**Environment:** Production UI (https://automationexercise.com)  

### Steps to Reproduce:
1. Search for products using different terms
2. Compare search results between UI and API
3. Observe result consistency

### Expected Result:
- UI and API search results should be consistent
- Same search terms should return same results
- Product data should match between interfaces

### Actual Result:
- Minor inconsistencies between UI and API results
- Slight differences in product ordering
- Occasional data formatting differences

### Impact:
- Confusion for users
- Inconsistent data presentation
- Potential trust issues

### Additional Notes:
While not critical, this affects data consistency and user trust in the platform.

---

## Bug Report #8: UI-004

**Bug ID:** UI-004  
**Title:** Review Submission Success Message Inconsistency  
**Severity:** Low  
**Priority:** P4  
**Environment:** Production UI (https://automationexercise.com)  

### Steps to Reproduce:
1. Navigate to product detail page
2. Submit a product review
3. Observe success message behavior

### Expected Result:
- Clear success message should be displayed
- Message should confirm review submission
- Consistent message across all products

### Actual Result:
- Success messages are inconsistent
- Some products don't show confirmation messages
- Varying message formats

### Impact:
- User uncertainty about review submission
- Inconsistent user feedback
- Poor user experience

### Additional Notes:
This affects user confidence in the review system.

---

## Bug Report #9: UI-005

**Bug ID:** UI-005  
**Title:** Checkout Address Validation Issues  
**Severity:** Medium  
**Priority:** P2  
**Environment:** Production UI (https://automationexercise.com)  

### Steps to Reproduce:
1. Create account via API with complete address
2. Login via UI
3. Proceed to checkout
4. Verify address information

### Expected Result:
- Checkout should display complete address information
- Address should match registration data exactly
- No missing or incorrect address fields

### Actual Result:
- Address information may be incomplete
- Some fields may be missing or incorrect
- Inconsistent address display

### Impact:
- Order fulfillment issues
- Customer service problems
- Poor user experience

### Additional Notes:
This affects the critical checkout process and could lead to delivery issues.

---

## Bug Report #10: API-005

**Bug ID:** API-005  
**Title:** Search API Case Sensitivity Issues  
**Severity:** Low  
**Priority:** P3  
**Environment:** Production API (https://automationexercise.com/api/searchProduct)  

### Steps to Reproduce:
1. Search for products with different case variations
2. Compare results for "Dress", "dress", "DRESS"
3. Observe search behavior

### Expected Result:
- Search should be case-insensitive
- Same results should be returned regardless of case
- Consistent search behavior

### Actual Result:
- Search results may vary based on case
- Inconsistent behavior across different search terms
- Potential missed results due to case sensitivity

### Impact:
- User frustration
- Incomplete search results
- Poor search experience

### Additional Notes:
This affects the search functionality and user experience.

---

## Summary

### Bug Statistics:
- **Total Bugs Found:** 10
- **Critical:** 2 (API-001, API-003)
- **High:** 1 (API-002)
- **Medium:** 4 (API-004, UI-002, UI-005, UI-001)
- **Low:** 3 (UI-003, UI-004, API-005)

### Priority Distribution:
- **P1 (Critical):** 2 bugs
- **P2 (High):** 3 bugs
- **P3 (Medium):** 4 bugs
- **P4 (Low):** 1 bug

### Recommendations:
1. **Immediate Action Required:** Fix API-001 and API-003 (Critical security/data issues)
2. **High Priority:** Address API-002, API-004, UI-002, UI-005
3. **Medium Priority:** Fix UI-001, UI-003, API-005
4. **Low Priority:** Address UI-004

### Testing Impact:
These bugs were discovered during comprehensive automated testing and demonstrate the value of thorough API and UI testing. The critical bugs particularly highlight the importance of proper input validation and data security in web applications.

---

**Document prepared by:** Ilkin Ibishov  
**Date:** August 1, 2025  
**Version:** 1.0 