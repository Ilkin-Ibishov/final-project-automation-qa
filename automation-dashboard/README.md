# 🌐 QA Automation Dashboard

**Web-based interface for running and monitoring all automation tests**

A beautiful, modern web dashboard that allows you to run and monitor all your automation tests (Pytest, Robot Framework, k6) through an intuitive web interface.

## 🚀 Features

### ✅ **Multi-Framework Support**
- **Pytest (Playwright)** - UI, API, and Combined tests
- **Robot Framework** - Keyword-driven testing
- **k6** - Load and performance testing

### ✅ **Real-Time Monitoring**
- Live test execution status
- Real-time system metrics (CPU, Memory, Disk)
- WebSocket-based updates
- Progress tracking

### ✅ **Interactive UI**
- Modern, responsive design
- One-click test execution
- Quick action buttons
- Real-time notifications

### ✅ **Test Management**
- Run specific test suites
- View test results in real-time
- Access test reports
- Download test artifacts

### ✅ **System Monitoring**
- CPU usage monitoring
- Memory usage tracking
- Disk space monitoring
- Connection status

## 📁 Project Structure

```
automation-dashboard/
├── app.py                 # Main Flask application
├── static/
│   ├── css/
│   │   └── dashboard.css  # Custom styles
│   └── js/
│       └── dashboard.js   # Frontend logic
├── templates/
│   └── dashboard.html     # Main dashboard template
└── README.md              # This file
```

## 🛠️ Installation

### Prerequisites
```bash
# Make sure you have the main project dependencies installed
cd /path/to/DevHub-Final-Project
source venv/bin/activate
pip install -r requirements.txt
```

### Start the Dashboard
```bash
# Navigate to dashboard directory
cd automation-dashboard

# Run the dashboard
python app.py
```

### Access the Dashboard
- **URL:** http://localhost:5000
- **API Endpoints:** http://localhost:5000/api/

## 🎯 How to Use

### 1. **Select Framework**
Choose from:
- **Pytest** - For Playwright-based tests
- **Robot Framework** - For keyword-driven tests
- **k6** - For load testing

### 2. **Choose Test Type**
- **UI Tests** - Browser automation tests
- **API Tests** - REST API testing
- **Combined Tests** - Integration scenarios
- **Load Tests** - Performance testing

### 3. **Run Tests**
- Click **"Run Test"** button
- Use **Quick Actions** for common scenarios
- Monitor real-time progress

### 4. **View Results**
- Real-time test status updates
- View detailed test results
- Access generated reports
- Download test artifacts

## 🔧 API Endpoints

### Test Execution
- `POST /api/run-test` - Run a specific test
- `GET /api/test-status` - Get current test status

### Reports
- `GET /api/reports` - List available reports
- `GET /reports/<filename>` - Download specific report

### System Info
- `GET /api/system-info` - Get system metrics

## 🎨 UI Components

### **System Monitoring Cards**
- CPU Usage (real-time)
- Memory Usage (real-time)
- Disk Usage (real-time)
- Running Tests Count

### **Test Controls**
- Framework selection dropdown
- Test type selection
- Specific test selection
- Run button with loading states

### **Quick Actions**
- One-click UI test execution
- One-click API test execution
- One-click Robot Framework tests
- One-click load testing

### **Test Results Panel**
- Real-time test status
- Success/failure indicators
- Error messages and logs
- Execution time tracking

### **Reports Section**
- List of available reports
- View reports in browser
- Download report files
- Report metadata

## 🔌 WebSocket Events

### Client → Server
- `connect` - Client connection
- `disconnect` - Client disconnection

### Server → Client
- `test_started` - Test execution started
- `test_completed` - Test execution completed
- `test_failed` - Test execution failed

## 📊 Dashboard Features

### **Real-Time Updates**
- Live test execution status
- System resource monitoring
- Connection status indicators
- Toast notifications

### **Interactive Elements**
- Hover effects on cards
- Loading animations
- Progress indicators
- Responsive design

### **User Experience**
- Intuitive navigation
- Clear visual feedback
- Error handling
- Mobile-responsive

## 🚀 Quick Start Guide

### 1. **Start the Dashboard**
```bash
cd automation-dashboard
python app.py
```

### 2. **Open Browser**
Navigate to: http://localhost:5000

### 3. **Run Your First Test**
1. Select **"Pytest"** as framework
2. Select **"API"** as test type
3. Click **"Run Test"**
4. Watch real-time results!

### 4. **Try Quick Actions**
- Click **"Run API Tests"** for instant execution
- Click **"Run Robot Tests"** for keyword-driven testing
- Click **"Run Load Tests"** for performance testing

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Set custom port
export FLASK_PORT=5000

# Optional: Set debug mode
export FLASK_DEBUG=True
```

### Customization
- Modify `static/css/dashboard.css` for styling
- Update `static/js/dashboard.js` for behavior
- Edit `templates/dashboard.html` for layout

## 📈 Monitoring & Analytics

### **System Metrics**
- Real-time CPU monitoring
- Memory usage tracking
- Disk space monitoring
- Network connectivity

### **Test Analytics**
- Test execution time
- Success/failure rates
- Framework performance
- Resource utilization

## 🛡️ Security Features

### **Input Validation**
- Framework selection validation
- Test type validation
- File path sanitization

### **Error Handling**
- Graceful error recovery
- User-friendly error messages
- Logging and debugging

## 🔄 Integration

### **CI/CD Pipeline**
```yaml
# Example GitHub Actions integration
- name: Run Dashboard Tests
  run: |
    cd automation-dashboard
    python app.py &
    sleep 10
    curl -X POST http://localhost:5000/api/run-test \
      -H "Content-Type: application/json" \
      -d '{"framework": "pytest", "type": "api"}'
```

### **External Tools**
- Jenkins integration
- GitLab CI integration
- Docker containerization
- Kubernetes deployment

## 🐛 Troubleshooting

### **Common Issues**

#### Dashboard won't start
```bash
# Check if port is in use
lsof -i :5000

# Check Python dependencies
pip list | grep flask
```

#### Tests not running
```bash
# Check virtual environment
source venv/bin/activate

# Check test framework installation
pytest --version
robot --version
k6 version
```

#### WebSocket connection issues
```bash
# Check firewall settings
sudo ufw status

# Check browser console for errors
F12 → Console tab
```

## 📚 API Documentation

### **Run Test Endpoint**
```http
POST /api/run-test
Content-Type: application/json

{
  "framework": "pytest",
  "type": "api",
  "name": "test_api_001_products_list.py"
}
```

### **Response Format**
```json
{
  "test_id": "pytest_api_test_api_001_products_list_1234567890",
  "status": "started"
}
```

## 🎉 Benefits

### **For QA Engineers**
- No command-line knowledge required
- Visual test execution
- Real-time monitoring
- Easy report access

### **For Teams**
- Centralized test management
- Shared test execution
- Collaborative debugging
- Performance monitoring

### **For Management**
- Test execution visibility
- Resource utilization tracking
- Success rate monitoring
- Automated reporting

## 🔮 Future Enhancements

### **Planned Features**
- Test scheduling
- Email notifications
- Advanced reporting
- Test history
- User authentication
- Role-based access
- Test parallelization
- Custom dashboards

### **Integration Possibilities**
- JIRA integration
- Slack notifications
- Grafana dashboards
- Prometheus metrics
- ELK stack logging

---

**🎉 The QA Automation Dashboard provides a modern, user-friendly interface for running and monitoring all your automation tests!**

**Built with:** Flask, Socket.IO, Bootstrap, Font Awesome  
**Created by:** Ilkin Ibishov  
**Project:** QA Automation Final Project 