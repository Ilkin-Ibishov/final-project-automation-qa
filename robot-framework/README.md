# 🤖 Robot Framework Implementation

**QA Automation Final Project - Robot Framework Component**

This directory contains the Robot Framework implementation for the QA Automation Final Project, providing an alternative approach to test automation using keyword-driven testing.

## 📁 Directory Structure

```
robot-framework/
├── keywords/
│   ├── ui_keywords.robot      # UI automation keywords
│   └── api_keywords.robot     # API testing keywords
├── tests/
│   ├── ui_tests.robot         # UI test cases
│   ├── api_tests.robot        # API test cases
│   └── combined_tests.robot   # Combined UI+API tests
├── resources/
│   ├── common.robot           # Common resources and keywords
│   ├── variables.robot        # Test variables and constants
│   └── locators.robot         # Web element locators
├── results/
│   ├── reports/               # Test reports
│   └── screenshots/           # Failure screenshots
├── robot.yaml                 # Robot Framework configuration
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites
```bash
# Install Robot Framework dependencies
pip install robotframework==6.1.1
pip install robotframework-seleniumlibrary==6.2.0
pip install robotframework-requests==0.9.5
pip install robotframework-pabot==2.16.0

# Install Chrome WebDriver (if not using Playwright)
# Download from: https://chromedriver.chromium.org/
```

### Running Tests

#### Run All Tests
```bash
cd robot-framework
robot robot.yaml
```

#### Run Specific Test Suites
```bash
# UI Tests only
robot tests/ui_tests.robot

# API Tests only
robot tests/api_tests.robot

# Combined Tests only
robot tests/combined_tests.robot
```

#### Run Tests by Tags
```bash
# Positive tests only
robot --include positive tests/

# UI tests only
robot --include ui tests/

# API tests only
robot --include api tests/

# Registration tests only
robot --include registration tests/
```

#### Run Tests with Custom Output
```bash
# Custom output directory
robot --outputdir custom_results tests/

# Generate different report formats
robot --report report.html --log log.html tests/

# Run with verbose output
robot --console verbose tests/
```

## 📊 Test Coverage

### UI Tests (15 Test Cases)
- **User Registration** (3 tests)
  - Successful registration
  - Invalid data validation
  - Special characters handling

- **User Login** (2 tests)
  - Successful login
  - Invalid credentials

- **Product Search** (3 tests)
  - Search functionality
  - Empty search handling
  - Multiple searches

- **Cart Operations** (3 tests)
  - Add to cart
  - Cart persistence
  - Empty cart validation

- **Contact Form** (3 tests)
  - Form submission
  - File upload
  - Validation

- **Edge Cases** (1 test)
  - Special character handling

### API Tests (15 Test Cases)
- **Products API** (4 tests)
  - Get all products
  - Search products
  - Response validation
  - Performance testing

- **User Account API** (6 tests)
  - Create account
  - Get user details
  - Delete account
  - Complete lifecycle
  - Invalid data handling
  - Non-existent user handling

- **Performance Tests** (3 tests)
  - Response time validation
  - Multiple API calls
  - Consistency testing

- **Edge Cases** (2 tests)
  - Special characters
  - Empty data handling

### Combined Tests (10 Test Cases)
- **Integration Scenarios** (10 tests)
  - UI-API consistency
  - Cross-interface validation
  - End-to-end workflows
  - Performance comparison
  - Data validation integration

## 🛠️ Keywords and Resources

### UI Keywords
- **User Registration**: Complete registration workflow
- **User Login**: Login/logout functionality
- **Product Search**: Search and validation
- **Cart Operations**: Add, view, verify cart
- **Contact Form**: Form submission and validation
- **Account Management**: Account cleanup

### API Keywords
- **Products API**: Get, search, validate products
- **User Account API**: CRUD operations
- **Performance Testing**: Response time validation
- **Error Handling**: Invalid data testing
- **Workflow Testing**: Complete API workflows

### Common Resources
- **Browser Management**: Setup, teardown, navigation
- **Element Interaction**: Wait, click, input, verify
- **Data Generation**: Unique emails, names, timestamps
- **Screenshot Management**: Failure screenshots
- **Alert Handling**: JavaScript alert management

## 📈 Test Results

### Reports Generated
- **log.html**: Detailed test execution log
- **report.html**: Test execution summary
- **junit.xml**: JUnit format for CI/CD integration
- **screenshots/**: Failure screenshots

### Metrics Tracked
- **Test Execution Time**: Individual and total execution time
- **Pass/Fail Rates**: Success and failure statistics
- **Response Times**: API performance metrics
- **Element Interaction**: UI element response times

## 🔧 Configuration

### robot.yaml Settings
- **Output Directory**: `results/`
- **Timeout**: 30 seconds per test
- **Screenshots**: Automatic on failure
- **Parallel Execution**: Single process (configurable)
- **Tags**: Include positive, exclude skip

### Browser Settings
- **Browser**: Chrome (configurable)
- **Window Size**: 1920x1080
- **Implicit Wait**: 10 seconds
- **Page Load Timeout**: 30 seconds

## 🎯 Key Features

### ✅ Implemented Features
1. **Keyword-Driven Testing**: Reusable keywords for common operations
2. **Page Object Model**: Organized locators and page interactions
3. **API Testing**: Complete REST API testing capabilities
4. **Data-Driven Testing**: Variable files for test data
5. **Tag-Based Execution**: Selective test execution
6. **Comprehensive Reporting**: HTML, XML, and console reports
7. **Screenshot Capture**: Automatic failure screenshots
8. **Performance Testing**: Response time validation
9. **Integration Testing**: UI and API combined scenarios
10. **Error Handling**: Robust error management

### 🏆 Advanced Features
- **Cross-Browser Support**: Chrome, Firefox, Safari ready
- **Parallel Execution**: Multi-process test execution
- **CI/CD Integration**: JUnit XML output
- **Custom Keywords**: Extensible keyword library
- **Data Validation**: Comprehensive data verification
- **Performance Monitoring**: Response time tracking

## 📚 Documentation

### Test Documentation
Each test case includes:
- **Documentation**: Clear test description
- **Tags**: Categorization (ui, api, positive, negative, etc.)
- **Setup/Teardown**: Test environment management
- **Keywords**: Reusable test steps

### Keyword Documentation
Each keyword includes:
- **Arguments**: Input parameters
- **Documentation**: Purpose and usage
- **Return Values**: Output data
- **Examples**: Usage examples

## 🚀 Future Enhancements

### Potential Improvements
1. **Mobile Testing**: Appium integration
2. **Visual Testing**: Screenshot comparison
3. **Database Testing**: Database validation
4. **Security Testing**: Security scan integration
5. **Load Testing**: Performance testing integration
6. **Cloud Testing**: Sauce Labs/BrowserStack integration

## 📞 Support

For questions or issues with Robot Framework implementation:
- **Student**: Ilkin Ibishov
- **Course**: Devhub Academy
- **Project**: QA Automation Final Project
- **Date**: August 2025

---

**🤖 This Robot Framework implementation provides a comprehensive alternative to Playwright testing with keyword-driven approach and extensive test coverage!** 