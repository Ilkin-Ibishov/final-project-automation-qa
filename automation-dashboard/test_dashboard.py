#!/usr/bin/env python3
"""
Test script to verify dashboard functionality
"""

import requests
import json
import time

def test_dashboard_api():
    """Test dashboard API endpoints"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing QA Automation Dashboard...")
    
    # Test 1: System Info
    print("\n1. Testing System Info API...")
    try:
        response = requests.get(f"{base_url}/api/system-info")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ System Info: CPU={data.get('cpu_percent', 'N/A')}%, Memory={data.get('memory_percent', 'N/A')}%")
        else:
            print(f"❌ System Info failed: {response.status_code}")
    except Exception as e:
        print(f"❌ System Info error: {e}")
    
    # Test 2: Reports API
    print("\n2. Testing Reports API...")
    try:
        response = requests.get(f"{base_url}/api/reports")
        if response.status_code == 200:
            reports = response.json()
            print(f"✅ Reports API: Found {len(reports)} reports")
        else:
            print(f"❌ Reports API failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Reports API error: {e}")
    
    # Test 3: Test Status API
    print("\n3. Testing Test Status API...")
    try:
        response = requests.get(f"{base_url}/api/test-status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test Status: {len(data.get('running_tests', {}))} running tests")
        else:
            print(f"❌ Test Status failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Test Status error: {e}")
    
    # Test 4: Run Robot Framework Test
    print("\n4. Testing Robot Framework Test Execution...")
    try:
        test_data = {
            "framework": "robot",
            "type": "api",
            "name": None
        }
        response = requests.post(
            f"{base_url}/api/run-test",
            headers={"Content-Type": "application/json"},
            data=json.dumps(test_data)
        )
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test Execution Started: {data.get('test_id', 'N/A')}")
            
            # Wait a bit and check status
            time.sleep(2)
            status_response = requests.get(f"{base_url}/api/test-status")
            if status_response.status_code == 200:
                status_data = status_response.json()
                running_tests = status_data.get('running_tests', {})
                if running_tests:
                    print(f"✅ Test is running: {list(running_tests.keys())[0]}")
                else:
                    print("⚠️ No running tests found")
        else:
            print(f"❌ Test Execution failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Test Execution error: {e}")
    
    # Test 5: Run Simple Robot Test
    print("\n5. Testing Simple Robot Test...")
    try:
        test_data = {
            "framework": "robot",
            "type": "api",
            "name": "working_api_test"
        }
        response = requests.post(
            f"{base_url}/api/run-test",
            headers={"Content-Type": "application/json"},
            data=json.dumps(test_data)
        )
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Simple Test Started: {data.get('test_id', 'N/A')}")
        else:
            print(f"❌ Simple Test failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Simple Test error: {e}")
    
    print("\n🎯 Dashboard Test Complete!")

if __name__ == "__main__":
    test_dashboard_api() 