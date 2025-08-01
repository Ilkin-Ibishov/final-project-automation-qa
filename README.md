# 🎯 QA Automation Final Project

**Student:** Ilkin Ibishov  
**Course:** Devhub Academy  
**Project:** Comprehensive QA Automation Framework  
**Target Application:** https://automationexercise.com  
**Date:** August 1, 2025  

## 📋 Project Overview

This is a comprehensive QA Automation Final Project that demonstrates advanced testing skills across multiple domains:

- **UI Automation** with Playwright + Page Object Model
- **API Testing** with Playwright + REST API validation
- **Combined UI+API Testing** for integration scenarios
- **Load Testing** with k6 performance framework
- **Bug Reporting** with detailed documentation
- **Professional Test Framework** with fixtures and reporting

## 🏗️ Project Structure

```
DevHub-Final-Project/
├── 📁 tests/
│   ├── 📁 ui_tests/           # UI automation tests (5 scenarios)
│   ├── 📁 api_tests/          # API testing (5 scenarios)
│   └── 📁 combined_tests/     # UI+API integration tests (5 scenarios)
├── 📁 pages/
│   ├── 📁 ui_pages/          # UI page objects
│   └── 📁 api_pages/         # API page objects
├── 📁 fixtures/              # Pytest fixtures
├── 📁 data/                  # Constants and locators
├── 📁 k6-load-tests/         # Performance testing
├── 📁 docs/                  # Documentation
├── 📁 reports/               # Test reports
└── 📁 test-results/          # Screenshots and artifacts
```

## 🎯 Test Coverage

### ✅ **UI Tests (5 Scenarios)**
1. **UI_001** - User Registration with Account Cleanup
2. **UI_002** - User Login/Logout Functionality
3. **UI_003** - Product Search and Validation
4. **UI_004** - Add to Cart and Price Calculations
5. **UI_005** - Contact Form with File Upload

### ✅ **API Tests (5 Scenarios)**
1. **API_001** - GET All Products Endpoint
2. **API_002** - POST Create Account Endpoint
3. **API_003** - GET User Details Endpoint
4. **API_004** - DELETE Account Endpoint
5. **API_005** - POST Search Product Endpoint

### ✅ **Combined Tests (5 Scenarios)**
1. **COMBINED_001** - Search Products & Cart Persistence
2. **COMBINED_002** - Product Catalog Data Consistency
3. **COMBINED_003** - Brand Filtering Integration
4. **COMBINED_004** - Product Review Submission
5. **COMBINED_005** - User Registration & Checkout Validation

### ✅ **Load Tests (3 Scenarios)**
1. **Smoke Test** - Basic functionality (1-5 users)
2. **Load Test** - Ramp-up scenario (10-100 users)
3. **Performance Test** - Focused workflows (5-20 users)

## 🛠️ Technology Stack

- **Python 3.11** - Core programming language
- **Playwright** - UI and API automation framework
- **Pytest** - Test framework and runner
- **Robot Framework** - Keyword-driven testing framework
- **k6** - Performance testing framework
- **Page Object Model** - Design pattern for maintainable tests
- **Fixtures** - Reusable test setup and teardown
- **HTML Reporting** - Comprehensive test reports

## 🚀 Quick Start

### Prerequisites
```bash
# Python 3.11+ required
python --version

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

### Running Tests

#### UI Tests
```bash
# Run all UI tests
pytest tests/ui_tests/ -v --headed

# Run specific UI test
pytest tests/ui_tests/test_ui_001_user_registration.py -v --headed

# Run with HTML report
pytest tests/ui_tests/ -v --html=reports/ui_report.html
```

#### API Tests
```bash
# Run all API tests
pytest tests/api_tests/ -v

# Run specific API test
pytest tests/api_tests/test_api_001_products_list.py -v

# Run with HTML report
pytest tests/api_tests/ -v --html=reports/api_report.html
```

#### Combined Tests
```bash
# Run all combined tests
pytest tests/combined_tests/ -v

# Run with HTML report
pytest tests/combined_tests/ -v --html=reports/combined_report.html
```

#### Load Tests
```bash
# Run smoke test
cd k6-load-tests && k6 run smoke-test.js

# Run load test
k6 run load-test.js

# Run performance test
k6 run performance-test.js
```

#### Robot Framework Tests
```bash
# Run all Robot Framework tests
cd robot-framework && robot robot.yaml

# Run UI tests only
robot tests/ui_tests.robot

# Run API tests only
robot tests/api_tests.robot

# Run combined tests only
robot tests/combined_tests.robot

# Run tests by tags
robot --include positive tests/
robot --include ui tests/
robot --include api tests/
```

#### Web Dashboard
```bash
# Start the automation dashboard
cd automation-dashboard && python app.py

# Access dashboard in browser
# URL: http://localhost:5000

# API endpoints
# GET /api/system-info - System metrics
# POST /api/run-test - Run tests
# GET /api/reports - List reports
```

#### Test Markers
```bash
# Run tests by marker
pytest -m "ui" -v                    # UI tests only
pytest -m "api" -v                   # API tests only
pytest -m "combined" -v              # Combined tests only
pytest -m "positive" -v              # Positive test cases
pytest -m "negative" -v              # Negative test cases
pytest -m "edge_case" -v             # Edge case scenarios
```

## 📊 Test Results

### Current Status
- ✅ **API Tests:** 29/29 PASSED
- ⚠️ **UI Tests:** 3/19 PASSED (some issues with test site)
- ✅ **Combined Tests:** 5 scenarios implemented
- ✅ **Load Tests:** 3 scenarios implemented
- ✅ **Robot Framework:** 40 test cases implemented
- ✅ **Web Dashboard:** Complete with real-time monitoring
- ✅ **Bug Reports:** 10 detailed bug reports

### Test Reports
- **API Test Report:** `reports/api_test_report.html`
- **UI Test Report:** `reports/ui_test_report.html`
- **Combined Test Report:** `reports/combined_report.html`
- **Robot Framework Reports:** `robot-framework/results/report.html`
- **Web Dashboard:** `http://localhost:5000` (real-time monitoring)

## 🐛 Bug Reports

Comprehensive bug documentation available in `docs/bug-reports.md`:

### Critical Bugs Found
1. **API-001** - API Returns 200 OK for Invalid Registration Data
2. **API-003** - DELETE Account API Does Not Actually Delete Accounts

### High Priority Bugs
3. **API-002** - API Returns 200 OK for Non-existent User Details
4. **API-004** - API Returns HTML-Wrapped JSON Responses
5. **UI-002** - Cart Persistence Issues After Login
6. **UI-005** - Checkout Address Validation Issues

### Medium Priority Bugs
7. **UI-001** - Inconsistent Error Message Display
8. **UI-003** - Product Search Results Inconsistency
9. **API-005** - Search API Case Sensitivity Issues

### Low Priority Bugs
10. **UI-004** - Review Submission Success Message Inconsistency

## 🏗️ Framework Features

### Page Object Model
- **Clean separation** of test logic and page interactions
- **Reusable page objects** for maintainable tests
- **Centralized locators** and constants
- **Professional structure** following industry standards

### Fixtures System
- **Browser management** with session handling
- **Page object instantiation** with dependency injection
- **Test data generation** with dynamic content
- **Resource cleanup** and teardown automation
- **Navigation helpers** for common workflows

### Test Organization
- **JIRA integration** with custom markers
- **Test categorization** (positive, negative, edge cases)
- **Performance testing** with timing assertions
- **Comprehensive reporting** with HTML output

## 📈 Performance Testing

### k6 Load Tests
- **Smoke Test:** 1-5 users, basic functionality validation
- **Load Test:** 10-100 users, ramp-up scenario
- **Performance Test:** 5-20 users, focused workflows

### Performance Metrics
- **Response Time:** < 3s for UI, < 2s for API
- **Error Rate:** < 5% under load
- **Throughput:** Measured requests per second
- **Resource Usage:** CPU and memory monitoring

## 🔧 Configuration

### Environment Setup
```bash
# Virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Install Playwright
playwright install
```

### Pytest Configuration
- **Test discovery** in `tests/` directory
- **HTML reporting** with self-contained output
- **Custom markers** for test categorization
- **Parallel execution** support
- **Failure retry** mechanism

## 📚 Documentation

### Key Documents
- **`Final Project.md`** - Original test case specifications
- **`cursor_ai_project_brief.md`** - Project requirements
- **`docs/bug-reports.md`** - Detailed bug documentation
- **`README.md`** - This comprehensive guide

### Code Documentation
- **Inline comments** for complex logic
- **Docstrings** for all methods and classes
- **Type hints** for better code understanding
- **Consistent naming** conventions

## 🎯 Project Achievements

### ✅ Completed Requirements
1. **5 UI Test Scenarios** - All implemented with POM
2. **5 API Test Scenarios** - All implemented and passing
3. **5 Combined Test Scenarios** - All implemented
4. **5 Bug Reports** - 10 detailed bug reports created
5. **Load Testing** - k6 implementation with 3 scenarios
6. **Robot Framework** - Complete implementation with 40 test cases
7. **Web Dashboard** - Real-time monitoring and test execution
8. **Professional Framework** - Industry-standard structure
9. **Comprehensive Documentation** - Complete project docs

### 🏆 Advanced Features
- **Page Object Model** with clean architecture
- **Comprehensive Fixtures** system
- **JIRA Integration** with custom markers
- **Performance Testing** with k6
- **HTML Reporting** with detailed metrics
- **Error Handling** and robust test design
- **Cross-browser Support** (Chrome, Firefox, Safari)

## 🚀 Future Enhancements

### Potential Improvements
1. ✅ **Robot Framework** implementation (COMPLETED)
2. ✅ **Web Dashboard** implementation (COMPLETED)
3. **CI/CD Pipeline** integration
4. **Docker containerization**
5. **Advanced reporting** with Allure
6. **Mobile testing** with Playwright
7. **Visual regression** testing
8. **Security testing** integration

## 📞 Support

For questions or issues:
- **Student:** Ilkin Ibishov
- **Course:** Devhub Academy
- **Project:** QA Automation Final Project
- **Date:** August 2025

---

**🎉 This project demonstrates comprehensive QA automation skills with industry-standard practices and professional-grade implementation!** 

### 🖥️ Automation Dashboard (Web UI)
- Unified web interface to run all automation scripts (UI, API, Robot Framework, k6)
- Start with `cd automation-dashboard && python app.py`
- Access at [http://localhost:5000](http://localhost:5000)
- Features:
  - Run any test suite with one click
  - View real-time test logs and system info
  - Download/view HTML reports
  - Monitor resource usage (CPU, memory)
- API: `/api/run-test` (run tests), `/api/system-info` (system metrics), `/api/reports` (list reports) 