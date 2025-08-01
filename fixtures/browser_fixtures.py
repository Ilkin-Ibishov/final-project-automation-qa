"""
Browser and Page Management Fixtures

This module contains fixtures for managing browser instances, contexts, and pages.
These fixtures handle the core Playwright browser lifecycle.
"""

import pytest
import os
from playwright.sync_api import sync_playwright, expect
from datetime import datetime


@pytest.fixture(scope="session")
def browser_context_args():
    """
    Browser context configuration with video recording and viewport settings.
    
    Returns:
        dict: Configuration dictionary for browser context
    """
    return {
        "viewport": {"width": 1920, "height": 1080},
        "record_video_dir": "test-results/videos",
        "record_video_size": {"width": 1920, "height": 1080}
    }


@pytest.fixture(scope="session")
def browser():
    """
    Browser instance for the entire test session.
    
    Yields:
        Browser: Chromium browser instance with optimized settings
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500,
            args=["--start-maximized", "--disable-web-security", "--disable-features=VizDisplayCompositor"]
        )
        yield browser
        browser.close()


@pytest.fixture(scope="function") 
def context(browser, browser_context_args):
    """
    Browser context with proper configuration and timeouts.
    
    Args:
        browser: Browser instance from browser fixture
        browser_context_args: Context configuration from browser_context_args fixture
        
    Yields:
        BrowserContext: Fresh browser context for each test
    """
    context = browser.new_context(**browser_context_args)
    
    # Set reasonable timeouts
    context.set_default_timeout(30000)  # 30 seconds for actions
    context.set_default_navigation_timeout(60000)  # 60 seconds for navigation
    
    yield context
    
    # Cleanup
    context.close()


@pytest.fixture(scope="function")
def page(context):
    """
    Page instance with error handling and automatic screenshot on failure.
    
    Args:
        context: Browser context from context fixture
        
    Yields:
        Page: Fresh page instance for each test
    """
    page = context.new_page()
    
    # Set expect timeout for assertions
    expect.set_options(timeout=10000)  # 10 seconds for expectations
    
    yield page
    
    # Take screenshot on failure (handled by pytest hook)
    if hasattr(page, '_test_failed'):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        os.makedirs("test-results/screenshots", exist_ok=True)
        screenshot_path = f"test-results/screenshots/failure_{timestamp}.png"
        page.screenshot(path=screenshot_path)
        print(f"Screenshot saved: {screenshot_path}")


@pytest.fixture(scope="session")
def browser_config():
    """
    Browser configuration for different device types and testing scenarios.
    
    Returns:
        dict: Configuration dictionary with device presets
    """
    return {
        "desktop": {"width": 1920, "height": 1080},
        "tablet": {"width": 768, "height": 1024},
        "mobile": {"width": 375, "height": 667},
        "desktop_hd": {"width": 2560, "height": 1440},
        "mobile_landscape": {"width": 667, "height": 375}
    } 