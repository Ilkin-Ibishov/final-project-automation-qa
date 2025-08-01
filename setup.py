#!/usr/bin/env python3
"""
QA Automation Framework Setup Script
This script sets up the complete test automation environment.
"""

import os
import sys
import subprocess
import platform


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text):
    """Print styled header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE} {text}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")


def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")


def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")


def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}✗ {text}{Colors.END}")


def print_info(text):
    """Print info message"""
    print(f"{Colors.CYAN}ℹ {text}{Colors.END}")


def run_command(command, description, ignore_errors=False):
    """Run shell command with proper error handling"""
    print_info(f"Running: {description}")
    
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            check=True, 
            capture_output=True, 
            text=True
        )
        print_success(f"Completed: {description}")
        return True
    except subprocess.CalledProcessError as e:
        if ignore_errors:
            print_warning(f"Warning: {description} - {e}")
            return False
        else:
            print_error(f"Failed: {description}")
            print_error(f"Error: {e}")
            print_error(f"Output: {e.stdout}")
            print_error(f"Error Output: {e.stderr}")
            return False


def check_python_version():
    """Check if Python version is compatible"""
    print_header("CHECKING PYTHON VERSION")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error(f"Python 3.8+ required. Current version: {version.major}.{version.minor}")
        return False
    
    print_success(f"Python version: {version.major}.{version.minor}.{version.micro}")
    return True


def setup_virtual_environment():
    """Create and activate virtual environment"""
    print_header("SETTING UP VIRTUAL ENVIRONMENT")
    
    # Create virtual environment
    if not os.path.exists("venv"):
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            return False
    else:
        print_success("Virtual environment already exists")
    
    # Check activation instructions
    system = platform.system().lower()
    if system == "windows":
        activate_cmd = "venv\\Scripts\\activate"
    else:
        activate_cmd = "source venv/bin/activate"
    
    print_info(f"To activate virtual environment, run: {activate_cmd}")
    return True


def install_dependencies():
    """Install Python dependencies"""
    print_header("INSTALLING PYTHON DEPENDENCIES")
    
    # Determine pip command
    pip_cmd = "venv/bin/pip" if platform.system().lower() != "windows" else "venv\\Scripts\\pip"
    
    # Upgrade pip first
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrading pip"):
        return False
    
    # Install requirements
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies"):
        return False
    
    return True


def install_playwright_browsers():
    """Install Playwright browsers"""
    print_header("INSTALLING PLAYWRIGHT BROWSERS")
    
    # Determine playwright command
    pw_cmd = "venv/bin/playwright" if platform.system().lower() != "windows" else "venv\\Scripts\\playwright"
    
    # Install browsers
    if not run_command(f"{pw_cmd} install chromium", "Installing Chromium browser"):
        return False
    
    if not run_command(f"{pw_cmd} install firefox", "Installing Firefox browser", ignore_errors=True):
        print_warning("Firefox installation failed - this is optional")
    
    if not run_command(f"{pw_cmd} install webkit", "Installing WebKit browser", ignore_errors=True):
        print_warning("WebKit installation failed - this is optional")
    
    return True


def create_directories():
    """Create necessary directories"""
    print_header("CREATING PROJECT DIRECTORIES")
    
    directories = [
        "test-results",
        "test-results/screenshots",
        "test-results/videos",
        "reports",
        "logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print_success(f"Created directory: {directory}")
    
    return True


def create_env_file():
    """Create .env file with default settings"""
    print_header("CREATING ENVIRONMENT CONFIGURATION")
    
    env_content = """# Test Automation Environment Configuration
# Browser settings
HEADLESS=false
SLOW_MO=500
BROWSER=chromium
TIMEOUT=30000

# Test settings
BASE_URL=https://automationexercise.com
TEST_ENVIRONMENT=staging

# Reporting
SCREENSHOT_ON_FAILURE=true
VIDEO_RECORDING=true
HTML_REPORT=true

# Parallel execution
MAX_WORKERS=3
"""
    
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write(env_content)
        print_success("Created .env file with default configuration")
    else:
        print_success(".env file already exists")
    
    return True


def run_test_verification():
    """Run a simple test to verify setup"""
    print_header("VERIFYING INSTALLATION")
    
    # Determine pytest command
    pytest_cmd = "venv/bin/pytest" if platform.system().lower() != "windows" else "venv\\Scripts\\pytest"
    
    # Run pytest collection only
    if run_command(f"{pytest_cmd} --collect-only tests/ui_tests/", "Collecting tests", ignore_errors=True):
        print_success("Test collection successful - framework is ready!")
        return True
    else:
        print_warning("Test collection had issues - please check the setup")
        return False


def print_completion_message():
    """Print setup completion message with usage instructions"""
    print_header("SETUP COMPLETED SUCCESSFULLY! 🎉")
    
    system = platform.system().lower()
    activate_cmd = "venv\\Scripts\\activate" if system == "windows" else "source venv/bin/activate"
    pytest_cmd = "venv\\Scripts\\pytest" if system == "windows" else "venv/bin/pytest"
    
    print(f"""
{Colors.BOLD}{Colors.GREEN}Your QA Automation Framework is ready!{Colors.END}

{Colors.BOLD}Next Steps:{Colors.END}

1. {Colors.CYAN}Activate Virtual Environment:{Colors.END}
   {Colors.WHITE}{activate_cmd}{Colors.END}

2. {Colors.CYAN}Run All UI Tests:{Colors.END}
   {Colors.WHITE}{pytest_cmd} tests/ui_tests/ -v{Colors.END}

3. {Colors.CYAN}Run Specific Test:{Colors.END}
   {Colors.WHITE}{pytest_cmd} tests/ui_tests/test_ui_001_user_registration.py -v{Colors.END}

4. {Colors.CYAN}Run Tests with HTML Report:{Colors.END}
   {Colors.WHITE}{pytest_cmd} tests/ui_tests/ --html=reports/report.html --self-contained-html{Colors.END}

5. {Colors.CYAN}Run Tests in Headful Mode:{Colors.END}
   {Colors.WHITE}{pytest_cmd} tests/ui_tests/ -v --headed --slowmo 1000{Colors.END}

6. {Colors.CYAN}Run Tests by Tags:{Colors.END}
   {Colors.WHITE}{pytest_cmd} tests/ui_tests/ -v -k "positive"{Colors.END}

{Colors.BOLD}Project Structure:{Colors.END}
📁 data/           - Constants and locators
📁 pages/          - Page Object Model classes  
📁 tests/ui_tests/ - UI test scenarios
📁 test-results/   - Screenshots and videos
📁 reports/        - HTML test reports

{Colors.BOLD}Happy Testing! 🚀{Colors.END}
""")


def main():
    """Main setup function"""
    print_header("QA AUTOMATION FRAMEWORK SETUP")
    print_info("Setting up complete test automation environment...")
    
    # Setup steps
    steps = [
        ("Checking Python version", check_python_version),
        ("Setting up virtual environment", setup_virtual_environment),
        ("Installing dependencies", install_dependencies),
        ("Installing Playwright browsers", install_playwright_browsers),
        ("Creating directories", create_directories),
        ("Creating environment configuration", create_env_file),
        ("Verifying installation", run_test_verification),
    ]
    
    # Execute setup steps
    for description, step_function in steps:
        if not step_function():
            print_error(f"Setup failed at step: {description}")
            sys.exit(1)
    
    # Print completion message
    print_completion_message()


if __name__ == "__main__":
    main() 