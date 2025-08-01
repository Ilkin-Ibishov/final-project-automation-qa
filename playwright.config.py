"""Playwright configuration for automation testing."""

from playwright.sync_api import sync_playwright
import os

# Base URL for the application under test
BASE_URL = "https://automationexercise.com"

# Browser configuration
BROWSER_CONFIG = {
    "headless": os.getenv("HEADLESS", "false").lower() == "true",
    "viewport": {"width": 1920, "height": 1080},
    "slow_mo": int(os.getenv("SLOW_MO", "0")),
}

# Timeout configuration
TIMEOUT_CONFIG = {
    "default_timeout": 30000,  # 30 seconds
    "navigation_timeout": 60000,  # 60 seconds
    "expect_timeout": 10000,  # 10 seconds
}

# Test data configuration
TEST_DATA_CONFIG = {
    "screenshot_on_failure": True,
    "video_on_failure": True,
    "trace_on_failure": True,
} 