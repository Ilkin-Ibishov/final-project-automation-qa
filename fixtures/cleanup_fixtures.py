"""
Cleanup and Resource Management Fixtures

This module contains fixtures for tracking and cleaning up resources created during testing.
Ensures proper cleanup of users, files, sessions, and other test artifacts.
"""

import pytest
import os
import shutil
from datetime import datetime


@pytest.fixture
def cleanup_user_accounts():
    """
    Track and cleanup created user accounts.
    
    Yields:
        callable: Function to add user accounts to cleanup list
    """
    created_accounts = []
    
    def add_account(user_data):
        """Add a user account to the cleanup tracking list."""
        created_accounts.append({
            "user_data": user_data,
            "created_at": datetime.now(),
            "cleanup_required": True
        })
        return user_data
    
    yield add_account
    
    # Cleanup logic would go here in a real implementation
    # For now, just log the accounts that were created
    if created_accounts:
        print(f"\n=== User Account Cleanup Summary ===")
        print(f"Total accounts created: {len(created_accounts)}")
        for i, account in enumerate(created_accounts, 1):
            user_info = account["user_data"]
            print(f"  {i}. User: {user_info.get('name', 'Unknown')} - {user_info.get('email', 'No email')}")
            print(f"     Created: {account['created_at'].strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 35)


@pytest.fixture
def cleanup_test_files():
    """
    Track and cleanup created test files.
    
    Yields:
        callable: Function to add files to cleanup list
    """
    created_files = []
    
    def add_file(file_path):
        """Add a file to the cleanup tracking list."""
        if os.path.exists(file_path):
            created_files.append({
                "path": file_path,
                "size": os.path.getsize(file_path),
                "created_at": datetime.now()
            })
        return file_path
    
    yield add_file
    
    # Cleanup all tracked files
    cleaned_count = 0
    total_size = 0
    
    for file_info in created_files:
        try:
            if os.path.exists(file_info["path"]):
                os.unlink(file_info["path"])
                cleaned_count += 1
                total_size += file_info["size"]
        except FileNotFoundError:
            pass  # File already deleted
        except PermissionError:
            print(f"Warning: Could not delete {file_info['path']} - Permission denied")
    
    if cleaned_count > 0:
        print(f"\n=== File Cleanup Summary ===")
        print(f"Files cleaned: {cleaned_count}/{len(created_files)}")
        print(f"Space freed: {total_size} bytes ({total_size/1024:.1f} KB)")
        print("=" * 28)


@pytest.fixture
def cleanup_directories():
    """
    Track and cleanup created directories.
    
    Yields:
        callable: Function to add directories to cleanup list
    """
    created_directories = []
    
    def add_directory(dir_path):
        """Add a directory to the cleanup tracking list."""
        if os.path.exists(dir_path) and os.path.isdir(dir_path):
            created_directories.append({
                "path": dir_path,
                "created_at": datetime.now()
            })
        return dir_path
    
    yield add_directory
    
    # Cleanup all tracked directories
    cleaned_count = 0
    
    for dir_info in created_directories:
        try:
            if os.path.exists(dir_info["path"]):
                shutil.rmtree(dir_info["path"])
                cleaned_count += 1
        except FileNotFoundError:
            pass  # Directory already deleted
        except PermissionError:
            print(f"Warning: Could not delete directory {dir_info['path']} - Permission denied")
    
    if cleaned_count > 0:
        print(f"\n=== Directory Cleanup Summary ===")
        print(f"Directories cleaned: {cleaned_count}/{len(created_directories)}")
        print("=" * 33)


@pytest.fixture
def cleanup_browser_data():
    """
    Track and cleanup browser-related data and sessions.
    
    Yields:
        callable: Function to add browser sessions to cleanup list
    """
    browser_sessions = []
    
    def add_session(session_info):
        """Add a browser session to the cleanup tracking list."""
        browser_sessions.append({
            "session_id": session_info.get("id", "unknown"),
            "browser": session_info.get("browser", "unknown"),
            "created_at": datetime.now(),
            "pages_visited": session_info.get("pages", [])
        })
        return session_info
    
    yield add_session
    
    # Log browser session summary
    if browser_sessions:
        print(f"\n=== Browser Session Summary ===")
        print(f"Total sessions: {len(browser_sessions)}")
        for i, session in enumerate(browser_sessions, 1):
            print(f"  {i}. Browser: {session['browser']} - Pages: {len(session['pages_visited'])}")
        print("=" * 31)


@pytest.fixture
def resource_monitor():
    """
    Monitor and track resource usage during test execution.
    
    Yields:
        dict: Dictionary containing resource monitoring functions
    """
    resources = {
        "start_time": datetime.now(),
        "files_created": 0,
        "directories_created": 0,
        "users_created": 0,
        "sessions_created": 0,
        "peak_memory": 0,
        "errors": []
    }
    
    def increment_counter(resource_type):
        """Increment a resource counter."""
        if resource_type in resources:
            resources[resource_type] += 1
    
    def add_error(error_info):
        """Add an error to the tracking list."""
        resources["errors"].append({
            "error": str(error_info),
            "timestamp": datetime.now()
        })
    
    def get_summary():
        """Get a summary of resource usage."""
        end_time = datetime.now()
        duration = end_time - resources["start_time"]
        
        return {
            "duration": str(duration),
            "files_created": resources["files_created"],
            "directories_created": resources["directories_created"],
            "users_created": resources["users_created"],
            "sessions_created": resources["sessions_created"],
            "errors_count": len(resources["errors"]),
            "start_time": resources["start_time"],
            "end_time": end_time
        }
    
    monitor = {
        "increment": increment_counter,
        "add_error": add_error,
        "get_summary": get_summary,
        "resources": resources
    }
    
    yield monitor
    
    # Print final resource summary
    summary = get_summary()
    print(f"\n=== Resource Usage Summary ===")
    print(f"Test Duration: {summary['duration']}")
    print(f"Files Created: {summary['files_created']}")
    print(f"Directories Created: {summary['directories_created']}")
    print(f"Users Created: {summary['users_created']}")
    print(f"Browser Sessions: {summary['sessions_created']}")
    print(f"Errors Encountered: {summary['errors_count']}")
    print("=" * 30)


@pytest.fixture
def test_data_cleanup():
    """
    Comprehensive test data cleanup coordinator.
    
    Yields:
        dict: Dictionary containing cleanup coordination functions
    """
    cleanup_tasks = []
    
    def register_cleanup(cleanup_func, description="Generic cleanup"):
        """Register a cleanup function to be executed later."""
        cleanup_tasks.append({
            "function": cleanup_func,
            "description": description,
            "registered_at": datetime.now()
        })
    
    def execute_cleanup(task_filter=None):
        """Execute registered cleanup tasks."""
        executed = 0
        failed = 0
        
        for task in cleanup_tasks:
            if task_filter and task_filter not in task["description"]:
                continue
                
            try:
                task["function"]()
                executed += 1
                print(f"✓ Completed: {task['description']}")
            except Exception as e:
                failed += 1
                print(f"✗ Failed: {task['description']} - {str(e)}")
        
        return {"executed": executed, "failed": failed}
    
    def get_cleanup_status():
        """Get status of registered cleanup tasks."""
        return {
            "total_tasks": len(cleanup_tasks),
            "tasks": [{"desc": task["description"], "registered": task["registered_at"]} 
                     for task in cleanup_tasks]
        }
    
    coordinator = {
        "register": register_cleanup,
        "execute": execute_cleanup,
        "status": get_cleanup_status
    }
    
    yield coordinator
    
    # Execute all cleanup tasks at the end
    if cleanup_tasks:
        print(f"\n=== Executing Cleanup Tasks ===")
        results = execute_cleanup()
        print(f"Tasks executed: {results['executed']}")
        print(f"Tasks failed: {results['failed']}")
        print("=" * 31)


@pytest.fixture(autouse=True)
def auto_cleanup_test_artifacts():
    """
    Automatically cleanup common test artifacts after each test.
    
    This fixture runs automatically for every test and handles basic cleanup.
    """
    # Setup - nothing to do before test
    yield
    
    # Teardown - cleanup after test
    artifacts_cleaned = 0
    
    # Clean up common temporary files
    temp_patterns = [
        "test_*.tmp",
        "*.log",
        "screenshot_*.png",
        "video_*.mp4"
    ]
    
    import glob
    for pattern in temp_patterns:
        for file_path in glob.glob(pattern):
            try:
                os.unlink(file_path)
                artifacts_cleaned += 1
            except (FileNotFoundError, PermissionError):
                pass
    
    # Clean up empty test directories
    test_dirs = ["temp", "tmp", "test-temp"]
    for dir_name in test_dirs:
        if os.path.exists(dir_name) and os.path.isdir(dir_name):
            try:
                if not os.listdir(dir_name):  # Directory is empty
                    os.rmdir(dir_name)
                    artifacts_cleaned += 1
            except (FileNotFoundError, PermissionError):
                pass
    
    # Only print if we actually cleaned something
    if artifacts_cleaned > 0:
        print(f"Auto-cleanup: {artifacts_cleaned} artifacts removed")


@pytest.fixture
def emergency_cleanup():
    """
    Emergency cleanup fixture for critical resource cleanup.
    
    This fixture provides functions for emergency cleanup scenarios
    when normal cleanup processes fail.
    
    Yields:
        dict: Dictionary containing emergency cleanup functions
    """
    def force_cleanup_all():
        """Force cleanup of all known resource types."""
        cleanup_actions = []
        
        # Force file cleanup
        try:
            temp_files = []
            for root, dirs, files in os.walk("."):
                for file in files:
                    if file.startswith("test_") and file.endswith((".tmp", ".temp")):
                        temp_files.append(os.path.join(root, file))
            
            for file_path in temp_files:
                try:
                    os.unlink(file_path)
                    cleanup_actions.append(f"Deleted: {file_path}")
                except:
                    cleanup_actions.append(f"Failed to delete: {file_path}")
        except Exception as e:
            cleanup_actions.append(f"File cleanup error: {str(e)}")
        
        # Force directory cleanup
        try:
            test_dirs = ["test-results/temp", "tmp", "temp"]
            for dir_path in test_dirs:
                if os.path.exists(dir_path):
                    try:
                        shutil.rmtree(dir_path)
                        cleanup_actions.append(f"Removed directory: {dir_path}")
                    except:
                        cleanup_actions.append(f"Failed to remove directory: {dir_path}")
        except Exception as e:
            cleanup_actions.append(f"Directory cleanup error: {str(e)}")
        
        return cleanup_actions
    
    def cleanup_by_age(max_age_hours=24):
        """Cleanup resources older than specified age."""
        from datetime import timedelta
        cutoff_time = datetime.now() - timedelta(hours=max_age_hours)
        
        cleaned_items = []
        
        # Find and cleanup old files
        for root, dirs, files in os.walk("."):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    if os.path.getctime(file_path) < cutoff_time.timestamp():
                        if file.startswith("test_") or file.endswith((".tmp", ".log")):
                            os.unlink(file_path)
                            cleaned_items.append(file_path)
                except:
                    pass
        
        return cleaned_items
    
    emergency_tools = {
        "force_cleanup": force_cleanup_all,
        "cleanup_by_age": cleanup_by_age
    }
    
    yield emergency_tools 