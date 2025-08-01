"""
Configuration and Environment Fixtures

This module contains fixtures for managing test configuration, environment settings,
and various testing scenarios with different configurations.
"""

import pytest
import os
from data.constants import CONSTANTS_API_BASE_URL


@pytest.fixture(scope="session")
def test_config():
    """
    Test configuration settings for the automation framework.
    
    Returns:
        dict: Dictionary containing test configuration parameters
    """
    return {
        "timeout": 30000,  # Default timeout in milliseconds
        "slow_mo": 500,    # Slow motion delay in milliseconds
        "headless": False, # Run browser in headed mode
        "screenshot_on_failure": True,
        "video_recording": True,
        "parallel_workers": 3,
        "retry_count": 2,
        "wait_timeout": 10000,  # Wait timeout for elements
        "navigation_timeout": 60000,  # Navigation timeout
        "browser_args": [
            "--start-maximized",
            "--disable-web-security",
            "--disable-features=VizDisplayCompositor"
        ]
    }


@pytest.fixture(scope="session")
def environment_config():
    """
    Environment-specific configuration settings.
    
    Returns:
        dict: Environment configuration parameters
    """
    env = os.getenv("TEST_ENVIRONMENT", "staging")
    
    configs = {
        "staging": {
            "base_url": "https://automationexercise.com/",
            "api_base_url": "https://automationexercise.com/api",
            "database_url": "staging_db_connection",
            "debug_mode": True,
            "log_level": "DEBUG"
        },
        "production": {
            "base_url": "https://automationexercise.com/",
            "api_base_url": "https://automationexercise.com/api",
            "database_url": "prod_db_connection",
            "debug_mode": False,
            "log_level": "INFO"
        },
        "development": {
            "base_url": "http://localhost:3000/",
            "api_base_url": "http://localhost:3001/api",
            "database_url": "dev_db_connection",
            "debug_mode": True,
            "log_level": "DEBUG"
        }
    }
    
    return configs.get(env, configs["staging"])


@pytest.fixture
def api_config():
    """
    API testing configuration and settings.
    
    Returns:
        dict: API configuration parameters
    """
    return {
        "base_url": CONSTANTS_API_BASE_URL,
        "timeout": 30,  # seconds
        "headers": {
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
            "User-Agent": "QA-Automation-Test-Suite/1.0"
        },
        "retry_attempts": 3,
        "retry_delay": 1,  # seconds
        "verify_ssl": True,
        "max_response_time": 5.0  # seconds
    }


@pytest.fixture
def performance_config():
    """
    Performance testing configuration parameters.
    
    Returns:
        dict: Performance testing settings
    """
    return {
        "max_page_load_time": 5.0,      # seconds
        "max_api_response_time": 3.0,   # seconds
        "max_search_time": 2.0,         # seconds
        "max_form_submit_time": 10.0,   # seconds
        "max_cart_operation_time": 4.0, # seconds
        "concurrent_users": 5,
        "test_duration": 60,            # seconds
        "ramp_up_time": 10,            # seconds
        "think_time": 1,               # seconds between actions
        "acceptable_failure_rate": 0.05  # 5%
    }


@pytest.fixture
def browser_configurations():
    """
    Different browser configurations for cross-browser testing.
    
    Returns:
        dict: Browser configuration options
    """
    return {
        "chromium_desktop": {
            "browser": "chromium",
            "headless": False,
            "viewport": {"width": 1920, "height": 1080},
            "args": ["--start-maximized"]
        },
        "firefox_desktop": {
            "browser": "firefox",
            "headless": False,
            "viewport": {"width": 1920, "height": 1080}
        },
        "webkit_desktop": {
            "browser": "webkit",
            "headless": False,
            "viewport": {"width": 1920, "height": 1080}
        },
        "mobile_chrome": {
            "browser": "chromium",
            "headless": False,
            "viewport": {"width": 375, "height": 667},
            "device_scale_factor": 2,
            "is_mobile": True,
            "has_touch": True
        },
        "tablet_chrome": {
            "browser": "chromium",
            "headless": False,
            "viewport": {"width": 768, "height": 1024},
            "device_scale_factor": 2,
            "is_mobile": True,
            "has_touch": True
        }
    }


@pytest.fixture
def reporting_config():
    """
    Test reporting and logging configuration.
    
    Returns:
        dict: Reporting configuration settings
    """
    return {
        "html_report": True,
        "json_report": True,
        "allure_report": True,
        "video_on_failure": True,
        "screenshot_on_failure": True,
        "console_logs": True,
        "network_logs": False,
        "trace_on_failure": True,
        "report_directory": "test-results",
        "log_level": "INFO",
        "include_browser_logs": True
    }


@pytest.fixture
def security_config():
    """
    Security testing configuration parameters.
    
    Returns:
        dict: Security testing settings
    """
    return {
        "xss_test_payloads": [
            "<script>alert('xss')</script>",
            "javascript:alert('xss')",
            "<img src=x onerror=alert('xss')>",
            "';alert('xss');//"
        ],
        "sql_injection_payloads": [
            "'; DROP TABLE users; --",
            "' OR '1'='1",
            "admin'--",
            "' UNION SELECT * FROM users --"
        ],
        "csrf_protection": True,
        "input_validation": True,
        "output_encoding": True,
        "session_security": True
    }


@pytest.fixture
def accessibility_config():
    """
    Accessibility testing configuration parameters.
    
    Returns:
        dict: Accessibility testing settings
    """
    return {
        "standards": ["WCAG2.1", "Section508"],
        "level": "AA",  # WCAG compliance level
        "color_contrast_ratio": 4.5,
        "keyboard_navigation": True,
        "screen_reader_support": True,
        "focus_management": True,
        "semantic_markup": True,
        "alt_text_validation": True,
        "form_labels": True
    }


@pytest.fixture
def load_test_config():
    """
    Load testing configuration parameters.
    
    Returns:
        dict: Load testing settings
    """
    return {
        "virtual_users": 10,
        "duration": "5m",
        "ramp_up": "30s",
        "scenarios": {
            "browse_products": {
                "weight": 60,
                "pages": ["/", "/products", "/products?search=dress"]
            },
            "user_registration": {
                "weight": 20,
                "pages": ["/", "/login", "/signup"]
            },
            "shopping_flow": {
                "weight": 20,
                "pages": ["/products", "/view_cart", "/checkout"]
            }
        },
        "thresholds": {
            "http_req_duration": "2s",
            "http_req_failed": "0.1%"
        }
    }


@pytest.fixture
def database_config():
    """
    Database configuration for API and data validation tests.
    
    Returns:
        dict: Database configuration settings
    """
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "database": os.getenv("DB_NAME", "test_db"),
        "username": os.getenv("DB_USER", "test_user"),
        "password": os.getenv("DB_PASS", "test_password"),
        "connection_timeout": 30,
        "query_timeout": 60,
        "pool_size": 5,
        "ssl_mode": "prefer"
    }


@pytest.fixture
def notification_config():
    """
    Test notification and alerting configuration.
    
    Returns:
        dict: Notification configuration settings
    """
    return {
        "slack_webhook": os.getenv("SLACK_WEBHOOK_URL"),
        "email_notifications": True,
        "email_recipients": ["qa-team@company.com", "dev-team@company.com"],
        "notify_on_failure": True,
        "notify_on_success": False,
        "include_screenshots": True,
        "include_logs": True,
        "summary_report": True
    }


@pytest.fixture(params=["chromium", "firefox", "webkit"])
def cross_browser_config(request):
    """
    Parameterized fixture for cross-browser testing.
    
    Args:
        request: pytest request object with browser parameter
        
    Returns:
        str: Browser name for parameterized testing
    """
    return request.param


@pytest.fixture
def feature_flags():
    """
    Feature flags for conditional testing scenarios.
    
    Returns:
        dict: Feature flag settings
    """
    return {
        "new_checkout_flow": os.getenv("FEATURE_NEW_CHECKOUT", "false").lower() == "true",
        "enhanced_search": os.getenv("FEATURE_ENHANCED_SEARCH", "true").lower() == "true",
        "social_login": os.getenv("FEATURE_SOCIAL_LOGIN", "false").lower() == "true",
        "product_reviews": os.getenv("FEATURE_PRODUCT_REVIEWS", "true").lower() == "true",
        "wishlist": os.getenv("FEATURE_WISHLIST", "false").lower() == "true",
        "live_chat": os.getenv("FEATURE_LIVE_CHAT", "false").lower() == "true"
    } 