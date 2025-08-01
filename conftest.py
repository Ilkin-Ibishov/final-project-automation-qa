"""
Main Configuration File for Pytest

This file imports all fixtures from organized fixture modules and provides
pytest configuration hooks for the QA automation framework.

The fixtures are organized into separate modules for better maintainability:
- browser_fixtures: Browser and page management
- page_fixtures: Page object instances  
- navigation_fixtures: Page navigation and verification
- data_fixtures: Test data generation and management
- auth_fixtures: User authentication and session management
- file_fixtures: File creation and cleanup
- shopping_fixtures: Shopping cart and product management
- config_fixtures: Configuration and environment settings
- cleanup_fixtures: Resource cleanup and management
"""

import pytest
import os
from datetime import datetime

# Import all fixtures from organized fixture modules
from fixtures.browser_fixtures import *
from fixtures.page_fixtures import *
from fixtures.navigation_fixtures import *
from fixtures.data_fixtures import *
from fixtures.auth_fixtures import *
from fixtures.file_fixtures import *
from fixtures.shopping_fixtures import *
from fixtures.config_fixtures import *
from fixtures.cleanup_fixtures import *
from fixtures.api_fixtures import *


# =============================================================================
# PYTEST CONFIGURATION HOOKS
# =============================================================================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot on test failure and mark page for cleanup.
    
    This hook runs after each test and captures screenshots when tests fail.
    It also provides metadata that can be used by other fixtures.
    """
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        # Mark page for screenshot capture
        if "page" in item.funcargs:
            item.funcargs["page"]._test_failed = True
            
        # Log test failure information
        print(f"\n❌ Test Failed: {item.name}")
        print(f"   Location: {item.fspath}::{item.function.__name__}")
        print(f"   Duration: {rep.duration:.2f}s")
        
        # Add failure info to test node for potential use by other hooks
        item._test_failure_info = {
            "test_name": item.name,
            "duration": rep.duration,
            "failure_time": datetime.now(),
            "error": str(rep.longrepr) if rep.longrepr else "Unknown error"
        }


def pytest_configure(config):
    """
    Configure test environment and create necessary directories.
    
    This hook runs once at the beginning of the test session to set up
    the testing environment and ensure all required directories exist.
    """
    print("🚀 Initializing QA Automation Framework...")
    
    # Create test results directories
    directories = [
        "test-results",
        "test-results/screenshots", 
        "test-results/videos",
        "test-results/traces",
        "reports",
        "logs",
        "temp"
    ]
    
    created_dirs = []
    for directory in directories:
        try:
            os.makedirs(directory, exist_ok=True)
            if not os.path.exists(directory):
                created_dirs.append(directory)
        except PermissionError:
            print(f"⚠️  Warning: Could not create directory {directory} - Permission denied")
    
    if created_dirs:
        print(f"📁 Created directories: {', '.join(created_dirs)}")
    
    # Register custom markers dynamically
    config.addinivalue_line(
        "markers", "fixture_test: Tests that specifically test fixture functionality"
    )
    config.addinivalue_line(
        "markers", "cleanup_test: Tests that verify cleanup functionality"
    )
    config.addinivalue_line(
        "markers", "integration_test: Tests that span multiple components"
    )
    config.addinivalue_line(
        "markers", "performance_test: Tests that measure performance metrics"
    )
    
    # Print configuration info
    print("✅ Framework initialized successfully")
    print(f"📊 Test session started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


def pytest_sessionstart(session):
    """
    Called after the Session object has been created.
    
    This hook is useful for setting up shared resources that need to be
    available for the entire test session.
    """
    print(f"\n{'='*60}")
    print(f"🎯 QA AUTOMATION FRAMEWORK - SESSION START")
    print(f"{'='*60}")
    print(f"📍 Working Directory: {os.getcwd()}")
    import sys
    print(f"🐍 Python Version: {sys.version.split()[0]}")
    print(f"🧪 Pytest Version: {pytest.__version__}")
    
    # Log fixture organization info
    print(f"\n📦 Fixture Organization:")
    print(f"   🌐 Browser Fixtures: Session and page management")
    print(f"   📄 Page Fixtures: Page object instances")
    print(f"   🧭 Navigation Fixtures: Automated page navigation")
    print(f"   📊 Data Fixtures: Test data generation")
    print(f"   🔐 Auth Fixtures: User authentication states")
    print(f"   📁 File Fixtures: Temporary file management")
    print(f"   🛒 Shopping Fixtures: Cart and product scenarios")
    print(f"   ⚙️  Config Fixtures: Environment settings")
    print(f"   🧹 Cleanup Fixtures: Resource management")
    print(f"{'='*60}\n")


def pytest_sessionfinish(session, exitstatus):
    """
    Called after whole test run finished.
    
    This hook provides a summary of the test session and can perform
    final cleanup operations.
    """
    print(f"\n{'='*60}")
    print(f"🏁 QA AUTOMATION FRAMEWORK - SESSION COMPLETE")
    print(f"{'='*60}")
    
    # Get test results summary
    if hasattr(session, 'testscollected'):
        total_tests = session.testscollected
        if hasattr(session, 'testsfailed'):
            failed_tests = session.testsfailed
            passed_tests = total_tests - failed_tests
        else:
            passed_tests = "Unknown"
            failed_tests = "Unknown"
        
        print(f"📊 Test Results Summary:")
        print(f"   ✅ Passed: {passed_tests}")
        print(f"   ❌ Failed: {failed_tests}")
        print(f"   📈 Total: {total_tests}")
    
    # Session timing
    print(f"🕐 Session completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Exit status interpretation
    status_messages = {
        0: "✅ All tests passed",
        1: "❌ Some tests failed", 
        2: "⚠️  Test execution interrupted",
        3: "🔧 Internal error occurred",
        4: "❓ Pytest usage error",
        5: "🚫 No tests collected"
    }
    
    status_msg = status_messages.get(exitstatus, f"❓ Unknown exit status: {exitstatus}")
    print(f"🎯 Exit Status: {status_msg}")
    print(f"{'='*60}\n")


def pytest_collection_modifyitems(config, items):
    """
    Modify collected test items.
    
    This hook can be used to modify test items after collection,
    such as adding markers, skipping tests, or reordering execution.
    """
    # Add automatic markers based on test file names
    for item in items:
        # Add UI marker for UI tests
        if "ui_tests" in str(item.fspath):
            item.add_marker(pytest.mark.ui)
        
        # Add API marker for API tests  
        if "api_tests" in str(item.fspath):
            item.add_marker(pytest.mark.api)
            
        # Add integration marker for combined tests
        if "integration" in str(item.fspath) or "combined" in str(item.fspath):
            item.add_marker(pytest.mark.integration)
            
        # Add performance marker for performance tests
        if "performance" in str(item.fspath) or "load" in str(item.fspath):
            item.add_marker(pytest.mark.performance)


def pytest_runtest_setup(item):
    """
    Called before each test item is executed.
    
    This hook can be used for per-test setup operations.
    """
    # Log test start (optional, can be verbose)
    if item.config.getoption("verbose") >= 2:
        print(f"\n🧪 Starting test: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    """
    Called after each test item is executed.
    
    This hook can be used for per-test cleanup operations.
    """
    # Log test completion (optional, can be verbose)  
    if item.config.getoption("verbose") >= 2:
        print(f"✅ Completed test: {item.name}")


# =============================================================================
# CUSTOM PYTEST MARKERS (Additional to pytest.ini)
# =============================================================================
# (Markers are now registered in the main pytest_configure hook above)


# =============================================================================
# ENVIRONMENT SETUP
# =============================================================================

# Set environment variables for consistent test execution
os.environ.setdefault("PYTHONPATH", os.getcwd())
os.environ.setdefault("PYTEST_CURRENT_TEST", "")

# Ensure UTF-8 encoding for consistent text handling
os.environ.setdefault("PYTHONIOENCODING", "utf-8")

print("🔧 Fixture configuration loaded - Ready for testing!") 