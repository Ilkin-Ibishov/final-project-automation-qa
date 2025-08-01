#!/usr/bin/env python3
"""
QA Automation Dashboard
A web-based interface to run and monitor all automation tests
"""

import os
import sys
import json
import subprocess
import threading
import time
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_socketio import SocketIO, emit
from flask_cors import CORS
import psutil

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = Flask(__name__)
app.config['SECRET_KEY'] = 'qa-automation-dashboard-2025'
socketio = SocketIO(app, cors_allowed_origins="*")
CORS(app)

# Global variables for test execution
running_tests = {}
test_results = {}

class TestRunner:
    """Manages test execution and reporting"""
    
    def __init__(self):
        self.project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
    def run_pytest_tests(self, test_type, test_name=None):
        """Run Pytest tests"""
        try:
            if test_name:
                if test_type == "ui":
                    cmd = ["pytest", f"tests/ui_tests/{test_name}", "-v", "--html=reports/ui_report.html", "--self-contained-html"]
                elif test_type == "api":
                    cmd = ["pytest", f"tests/api_tests/{test_name}", "-v", "--html=reports/api_report.html", "--self-contained-html"]
                elif test_type == "combined":
                    cmd = ["pytest", f"tests/combined_tests/{test_name}", "-v", "--html=reports/combined_report.html", "--self-contained-html"]
                else:
                    cmd = ["pytest", f"tests/{test_type}_tests/", "-v", "--html=reports/{test_type}_report.html", "--self-contained-html"]
            else:
                # Run all tests of the specified type
                if test_type == "ui":
                    cmd = ["pytest", "tests/ui_tests/", "-v", "--html=reports/ui_report.html", "--self-contained-html"]
                elif test_type == "api":
                    cmd = ["pytest", "tests/api_tests/", "-v", "--html=reports/api_report.html", "--self-contained-html"]
                elif test_type == "combined":
                    cmd = ["pytest", "tests/combined_tests/", "-v", "--html=reports/combined_report.html", "--self-contained-html"]
                else:
                    cmd = ["pytest", f"tests/{test_type}_tests/", "-v", "--html=reports/{test_type}_report.html", "--self-contained-html"]
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.project_root)
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'return_code': result.returncode
            }
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'return_code': -1
            }
    
    def run_robot_tests(self, test_type, test_name=None):
        """Run Robot Framework tests"""
        try:
            robot_dir = os.path.join(self.project_root, "robot-framework")
            if test_name:
                cmd = ["robot", f"tests/{test_name}.robot"]
            else:
                cmd = ["robot", f"tests/{test_type}_tests.robot"]
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=robot_dir)
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'return_code': result.returncode
            }
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'return_code': -1
            }
    
    def run_k6_tests(self, test_type):
        """Run k6 load tests"""
        try:
            k6_dir = os.path.join(self.project_root, "k6-load-tests")
            if test_type == "smoke":
                cmd = ["k6", "run", "smoke-test.js"]
            elif test_type == "load":
                cmd = ["k6", "run", "load-test.js"]
            elif test_type == "performance":
                cmd = ["k6", "run", "performance-test.js"]
            else:
                cmd = ["k6", "run", "smoke-test.js"]
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=k6_dir)
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'return_code': result.returncode
            }
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'return_code': -1
            }

test_runner = TestRunner()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/test-status')
def test_status():
    """Get current test execution status"""
    return jsonify({
        'running_tests': running_tests,
        'test_results': test_results
    })

@app.route('/api/run-test', methods=['POST'])
def run_test():
    """Run a specific test"""
    data = request.get_json()
    test_framework = data.get('framework')
    test_type = data.get('type')
    test_name = data.get('name')
    
    test_id = f"{test_framework}_{test_type}_{test_name or 'all'}_{int(time.time())}"
    
    def execute_test():
        try:
            running_tests[test_id] = {
                'status': 'running',
                'start_time': datetime.now().isoformat(),
                'framework': test_framework,
                'type': test_type,
                'name': test_name
            }
            
            socketio.emit('test_started', {
                'test_id': test_id,
                'framework': test_framework,
                'type': test_type,
                'name': test_name
            })
            
            if test_framework == 'pytest':
                result = test_runner.run_pytest_tests(test_type, test_name)
            elif test_framework == 'robot':
                result = test_runner.run_robot_tests(test_type, test_name)
            elif test_framework == 'k6':
                result = test_runner.run_k6_tests(test_type)
            else:
                result = {'success': False, 'error': 'Unknown framework'}
            
            running_tests[test_id]['status'] = 'completed'
            running_tests[test_id]['end_time'] = datetime.now().isoformat()
            running_tests[test_id]['result'] = result
            
            test_results[test_id] = running_tests[test_id]
            
            socketio.emit('test_completed', {
                'test_id': test_id,
                'result': result
            })
            
        except Exception as e:
            running_tests[test_id]['status'] = 'failed'
            running_tests[test_id]['error'] = str(e)
            socketio.emit('test_failed', {
                'test_id': test_id,
                'error': str(e)
            })
    
    thread = threading.Thread(target=execute_test)
    thread.start()
    
    return jsonify({'test_id': test_id, 'status': 'started'})

@app.route('/api/reports')
def get_reports():
    """Get available test reports"""
    reports_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'reports')
    reports = []
    
    if os.path.exists(reports_dir):
        for file in os.listdir(reports_dir):
            if file.endswith('.html'):
                reports.append({
                    'name': file,
                    'path': f'/reports/{file}',
                    'size': os.path.getsize(os.path.join(reports_dir, file)),
                    'modified': datetime.fromtimestamp(os.path.getmtime(os.path.join(reports_dir, file))).isoformat()
                })
    
    return jsonify(reports)

@app.route('/reports/<path:filename>')
def serve_report(filename):
    """Serve test reports"""
    reports_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'reports')
    return send_from_directory(reports_dir, filename)

@app.route('/api/system-info')
def system_info():
    """Get system information"""
    return jsonify({
        'cpu_percent': psutil.cpu_percent(),
        'memory_percent': psutil.virtual_memory().percent,
        'disk_percent': psutil.disk_usage('/').percent,
        'python_version': sys.version,
        'platform': sys.platform
    })

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    emit('connected', {'message': 'Connected to QA Automation Dashboard'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected')

if __name__ == '__main__':
    print("🚀 Starting QA Automation Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🔧 API endpoints available at: http://localhost:5000/api/")
    socketio.run(app, host='0.0.0.0', port=5000, debug=True) 