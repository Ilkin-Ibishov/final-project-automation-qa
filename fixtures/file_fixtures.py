"""
File and Resource Fixtures

This module contains fixtures for creating and managing temporary files and resources.
Includes automatic cleanup and various file types for testing upload functionality.
"""

import pytest
import tempfile
import os
from datetime import datetime
from pathlib import Path


@pytest.fixture
def test_file():
    """
    Create a temporary text file for upload testing.
    
    The file is automatically created with test content and cleaned up after use.
    
    Yields:
        str: Path to the temporary test file
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("QA Automation Test File\n")
        f.write(f"Created at: {datetime.now()}\n")
        f.write("=" * 50 + "\n")
        f.write("This is a test file for automation testing purposes.\n")
        f.write("It contains sample content to verify file upload functionality.\n")
        f.write("\nTest Content:\n")
        f.write("- File upload validation\n")
        f.write("- Form submission with attachments\n")
        f.write("- Error handling for file operations\n")
        f.write("\nEnd of test file.\n")
        temp_file_path = f.name
    
    yield temp_file_path
    
    # Automatic cleanup
    try:
        os.unlink(temp_file_path)
    except FileNotFoundError:
        pass  # File already deleted


@pytest.fixture
def test_image_file():
    """
    Create a temporary image file for image upload testing.
    
    Note: This creates a text file with image-like name for testing purposes.
    For real image testing, you would create actual image data.
    
    Yields:
        str: Path to the temporary image file
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.png', delete=False) as f:
        f.write("PNG_PLACEHOLDER_FOR_TESTING\n")
        f.write(f"Created: {datetime.now()}\n")
        f.write("This simulates an image file for upload testing.\n")
        temp_file_path = f.name
    
    yield temp_file_path
    
    # Automatic cleanup
    try:
        os.unlink(temp_file_path)
    except FileNotFoundError:
        pass


@pytest.fixture
def test_csv_file():
    """
    Create a temporary CSV file for data upload testing.
    
    Yields:
        str: Path to the temporary CSV file
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write("ID,Name,Email,Status\n")
        f.write("1,Test User 1,test1@example.com,Active\n")
        f.write("2,Test User 2,test2@example.com,Inactive\n")
        f.write("3,Test User 3,test3@example.com,Active\n")
        temp_file_path = f.name
    
    yield temp_file_path
    
    # Automatic cleanup
    try:
        os.unlink(temp_file_path)
    except FileNotFoundError:
        pass


@pytest.fixture
def test_large_file():
    """
    Create a temporary large file for testing file size limits.
    
    Creates a file with approximately 1MB of content.
    
    Yields:
        str: Path to the temporary large file
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("Large File Test Content\n")
        f.write(f"Created: {datetime.now()}\n")
        f.write("=" * 80 + "\n")
        
        # Write approximately 1MB of content
        content = "This is test content for large file testing. " * 100
        for i in range(200):  # 200 * 100 * ~45 chars ≈ 900KB
            f.write(f"Section {i+1}: {content}\n")
        
        f.write("End of large file test content.\n")
        temp_file_path = f.name
    
    yield temp_file_path
    
    # Automatic cleanup
    try:
        os.unlink(temp_file_path)
    except FileNotFoundError:
        pass


@pytest.fixture
def test_empty_file():
    """
    Create a temporary empty file for edge case testing.
    
    Yields:
        str: Path to the temporary empty file
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        # Write nothing - create empty file
        temp_file_path = f.name
    
    yield temp_file_path
    
    # Automatic cleanup
    try:
        os.unlink(temp_file_path)
    except FileNotFoundError:
        pass


@pytest.fixture
def test_files_collection():
    """
    Create a collection of different test files for comprehensive testing.
    
    Yields:
        dict: Dictionary containing paths to various test files
    """
    files = {}
    
    # Create text file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("Text file content for testing")
        files['text'] = f.name
    
    # Create image file (placeholder)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.jpg', delete=False) as f:
        f.write("JPEG_PLACEHOLDER")
        files['image'] = f.name
    
    # Create document file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.pdf', delete=False) as f:
        f.write("PDF_PLACEHOLDER")
        files['document'] = f.name
    
    # Create CSV file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write("col1,col2,col3\nval1,val2,val3")
        files['csv'] = f.name
    
    yield files
    
    # Cleanup all files
    for file_path in files.values():
        try:
            os.unlink(file_path)
        except FileNotFoundError:
            pass


@pytest.fixture
def test_directory():
    """
    Create a temporary directory for testing directory operations.
    
    Yields:
        str: Path to the temporary directory
    """
    temp_dir = tempfile.mkdtemp(prefix="qa_test_")
    
    # Create some test files in the directory
    test_files = [
        ("test1.txt", "Content of test file 1"),
        ("test2.txt", "Content of test file 2"),
        ("data.csv", "col1,col2\nval1,val2")
    ]
    
    for filename, content in test_files:
        file_path = os.path.join(temp_dir, filename)
        with open(file_path, 'w') as f:
            f.write(content)
    
    yield temp_dir
    
    # Cleanup directory and all contents
    import shutil
    try:
        shutil.rmtree(temp_dir)
    except FileNotFoundError:
        pass


@pytest.fixture
def file_upload_helper():
    """
    Provide helper functions for file upload operations.
    
    Returns:
        dict: Dictionary containing helper functions
    """
    def create_test_file(content="Test file content", suffix=".txt"):
        """Create a test file with specified content and suffix."""
        with tempfile.NamedTemporaryFile(mode='w', suffix=suffix, delete=False) as f:
            f.write(content)
            return f.name
    
    def get_file_size(file_path):
        """Get the size of a file in bytes."""
        return os.path.getsize(file_path)
    
    def verify_file_exists(file_path):
        """Verify that a file exists."""
        return os.path.isfile(file_path)
    
    def get_file_extension(file_path):
        """Get the file extension."""
        return Path(file_path).suffix
    
    def cleanup_file(file_path):
        """Clean up a single file."""
        try:
            os.unlink(file_path)
            return True
        except FileNotFoundError:
            return False
    
    return {
        "create_file": create_test_file,
        "get_size": get_file_size,
        "exists": verify_file_exists,
        "get_extension": get_file_extension,
        "cleanup": cleanup_file
    }


@pytest.fixture
def file_cleanup_tracker():
    """
    Track created files for cleanup purposes.
    
    Yields:
        callable: Function to add files to cleanup list
    """
    created_files = []
    
    def add_file(file_path):
        """Add a file to the cleanup list."""
        created_files.append(file_path)
        return file_path
    
    yield add_file
    
    # Cleanup all tracked files
    for file_path in created_files:
        try:
            os.unlink(file_path)
        except FileNotFoundError:
            pass
    
    if created_files:
        print(f"Cleaned up {len(created_files)} test files") 