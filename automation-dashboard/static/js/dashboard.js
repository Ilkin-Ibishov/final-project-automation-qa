// QA Automation Dashboard JavaScript

// Global variables
let socket;
let systemInfoInterval;
let testResults = [];
let runningTests = {};

// Initialize dashboard
document.addEventListener('DOMContentLoaded', function() {
    initializeSocket();
    initializeEventListeners();
    loadReports();
    startSystemInfoUpdates();
});

// Socket.IO initialization
function initializeSocket() {
    socket = io();
    
    socket.on('connect', function() {
        updateConnectionStatus(true);
        showToast('Connected to QA Automation Dashboard', 'success');
    });
    
    socket.on('disconnect', function() {
        updateConnectionStatus(false);
        showToast('Disconnected from dashboard', 'warning');
    });
    
    socket.on('test_started', function(data) {
        handleTestStarted(data);
    });
    
    socket.on('test_completed', function(data) {
        handleTestCompleted(data);
    });
    
    socket.on('test_failed', function(data) {
        handleTestFailed(data);
    });
}

// Initialize event listeners
function initializeEventListeners() {
    // Framework selection change
    document.getElementById('framework-select').addEventListener('change', function() {
        updateTestTypeOptions();
    });
    
    // Test type selection change
    document.getElementById('test-type-select').addEventListener('change', function() {
        updateSpecificTestOptions();
    });
    
    // Run test button
    document.getElementById('run-test-btn').addEventListener('click', function() {
        runSelectedTest();
    });
}

// Update test type options based on framework
function updateTestTypeOptions() {
    const framework = document.getElementById('framework-select').value;
    const testTypeSelect = document.getElementById('test-type-select');
    
    // Clear existing options
    testTypeSelect.innerHTML = '';
    
    if (framework === 'pytest') {
        testTypeSelect.innerHTML = `
            <option value="ui">UI Tests</option>
            <option value="api">API Tests</option>
            <option value="combined">Combined Tests</option>
        `;
    } else if (framework === 'robot') {
        testTypeSelect.innerHTML = `
            <option value="ui">UI Tests</option>
            <option value="api">API Tests</option>
            <option value="combined">Combined Tests</option>
        `;
    } else if (framework === 'k6') {
        testTypeSelect.innerHTML = `
            <option value="smoke">Smoke Test</option>
            <option value="load">Load Test</option>
            <option value="performance">Performance Test</option>
        `;
    }
    
    updateSpecificTestOptions();
}

// Update specific test options
function updateSpecificTestOptions() {
    const framework = document.getElementById('framework-select').value;
    const testType = document.getElementById('test-type-select').value;
    const specificTestDiv = document.getElementById('specific-test-div');
    const specificTestSelect = document.getElementById('specific-test-select');
    
    // For now, hide specific test selection
    specificTestDiv.style.display = 'none';
}

// Run selected test
function runSelectedTest() {
    const framework = document.getElementById('framework-select').value;
    const testType = document.getElementById('test-type-select').value;
    const testName = document.getElementById('specific-test-select').value || null;
    
    if (!framework || !testType) {
        showToast('Please select framework and test type', 'error');
        return;
    }
    
    const testData = {
        framework: framework,
        type: testType,
        name: testName
    };
    
    // Show loading modal
    showLoadingModal(`Running ${framework} ${testType} tests...`);
    
    // Send request to run test
    fetch('/api/run-test', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(testData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'started') {
            showToast(`Test started: ${data.test_id}`, 'info');
        } else {
            showToast('Failed to start test', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showToast('Error starting test', 'error');
        hideLoadingModal();
    });
}

// Quick test functions
function runQuickTest(framework, testType) {
    document.getElementById('framework-select').value = framework;
    document.getElementById('test-type-select').value = testType;
    updateTestTypeOptions();
    runSelectedTest();
}

// Handle test started
function handleTestStarted(data) {
    runningTests[data.test_id] = {
        status: 'running',
        framework: data.framework,
        type: data.type,
        name: data.name,
        start_time: new Date().toISOString()
    };
    
    updateRunningTestsCount();
    addTestResult(data.test_id, 'running', data);
    hideLoadingModal();
}

// Handle test completed
function handleTestCompleted(data) {
    const testId = data.test_id;
    const result = data.result;
    
    if (runningTests[testId]) {
        runningTests[testId].status = 'completed';
        runningTests[testId].result = result;
        runningTests[testId].end_time = new Date().toISOString();
    }
    
    updateRunningTestsCount();
    updateTestResult(testId, 'completed', result);
    
    if (result.success) {
        showToast(`Test completed successfully: ${testId}`, 'success');
    } else {
        showToast(`Test failed: ${testId}`, 'error');
    }
    
    // Reload reports after test completion
    setTimeout(loadReports, 1000);
}

// Handle test failed
function handleTestFailed(data) {
    const testId = data.test_id;
    
    if (runningTests[testId]) {
        runningTests[testId].status = 'failed';
        runningTests[testId].error = data.error;
        runningTests[testId].end_time = new Date().toISOString();
    }
    
    updateRunningTestsCount();
    updateTestResult(testId, 'failed', { error: data.error });
    showToast(`Test failed: ${data.error}`, 'error');
    hideLoadingModal();
}

// Add test result to UI
function addTestResult(testId, status, data) {
    const testResultsDiv = document.getElementById('test-results');
    
    const resultCard = document.createElement('div');
    resultCard.className = `test-result-card ${status}`;
    resultCard.id = `test-result-${testId}`;
    
    const statusClass = status === 'completed' ? 'success' : status === 'failed' ? 'failed' : 'running';
    const statusText = status === 'completed' ? 'Completed' : status === 'failed' ? 'Failed' : 'Running';
    
    resultCard.innerHTML = `
        <div class="test-result-header">
            <h6 class="test-result-title">
                <i class="fas fa-${getFrameworkIcon(data.framework)} me-2"></i>
                ${data.framework.toUpperCase()} ${data.type} Test
            </h6>
            <span class="test-result-status ${statusClass}">${statusText}</span>
        </div>
        <div class="test-result-details">
            <small class="text-muted">Test ID: ${testId}</small>
            ${status === 'running' ? '<div class="loading-spinner mt-2"></div>' : ''}
        </div>
    `;
    
    // Add to beginning of results
    testResultsDiv.insertBefore(resultCard, testResultsDiv.firstChild);
    
    // Limit to 10 results
    const results = testResultsDiv.querySelectorAll('.test-result-card');
    if (results.length > 10) {
        results[results.length - 1].remove();
    }
}

// Update test result
function updateTestResult(testId, status, result) {
    const resultCard = document.getElementById(`test-result-${testId}`);
    if (!resultCard) return;
    
    const statusClass = status === 'completed' ? 'success' : 'failed';
    const statusText = status === 'completed' ? 'Completed' : 'Failed';
    
    let detailsHtml = `<small class="text-muted">Test ID: ${testId}</small>`;
    
    if (status === 'completed') {
        if (result.success) {
            detailsHtml += `
                <div class="mt-2">
                    <span class="badge bg-success">Success</span>
                    <small class="text-muted ms-2">Return Code: ${result.return_code}</small>
                </div>
            `;
        } else {
            detailsHtml += `
                <div class="mt-2">
                    <span class="badge bg-danger">Failed</span>
                    <small class="text-muted ms-2">Return Code: ${result.return_code}</small>
                </div>
                ${result.error ? `<div class="code-block mt-2">${result.error}</div>` : ''}
            `;
        }
    } else if (status === 'failed') {
        detailsHtml += `
            <div class="mt-2">
                <span class="badge bg-danger">Failed</span>
            </div>
            ${result.error ? `<div class="code-block mt-2">${result.error}</div>` : ''}
        `;
    }
    
    resultCard.className = `test-result-card ${status}`;
    resultCard.querySelector('.test-result-status').className = `test-result-status ${statusClass}`;
    resultCard.querySelector('.test-result-status').textContent = statusText;
    resultCard.querySelector('.test-result-details').innerHTML = detailsHtml;
}

// Update running tests count
function updateRunningTestsCount() {
    const runningCount = Object.values(runningTests).filter(test => test.status === 'running').length;
    document.getElementById('running-tests-count').textContent = runningCount;
}

// Load reports
function loadReports() {
    fetch('/api/reports')
        .then(response => response.json())
        .then(reports => {
            displayReports(reports);
        })
        .catch(error => {
            console.error('Error loading reports:', error);
            document.getElementById('reports-list').innerHTML = `
                <div class="text-center text-muted">
                    <i class="fas fa-exclamation-triangle fa-2x mb-3"></i>
                    <p>Error loading reports</p>
                </div>
            `;
        });
}

// Display reports
function displayReports(reports) {
    const reportsList = document.getElementById('reports-list');
    
    if (reports.length === 0) {
        reportsList.innerHTML = `
            <div class="text-center text-muted">
                <i class="fas fa-file-alt fa-2x mb-3"></i>
                <p>No reports available</p>
            </div>
        `;
        return;
    }
    
    reportsList.innerHTML = reports.map(report => `
        <div class="report-item">
            <div class="report-info">
                <div class="report-name">${report.name}</div>
                <div class="report-meta">
                    Size: ${formatBytes(report.size)} | 
                    Modified: ${new Date(report.modified).toLocaleString()}
                </div>
            </div>
            <div class="report-actions">
                <button class="btn btn-sm btn-outline-primary" onclick="openReport('${report.path}')">
                    <i class="fas fa-eye me-1"></i> View
                </button>
                <button class="btn btn-sm btn-outline-secondary" onclick="downloadReport('${report.path}', '${report.name}')">
                    <i class="fas fa-download me-1"></i> Download
                </button>
            </div>
        </div>
    `).join('');
}

// Open report
function openReport(path) {
    window.open(path, '_blank');
}

// Download report
function downloadReport(path, filename) {
    const link = document.createElement('a');
    link.href = path;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Start system info updates
function startSystemInfoUpdates() {
    updateSystemInfo();
    systemInfoInterval = setInterval(updateSystemInfo, 5000); // Update every 5 seconds
}

// Update system info
function updateSystemInfo() {
    fetch('/api/system-info')
        .then(response => response.json())
        .then(data => {
            document.getElementById('cpu-usage').textContent = `${data.cpu_percent.toFixed(1)}%`;
            document.getElementById('memory-usage').textContent = `${data.memory_percent.toFixed(1)}%`;
            document.getElementById('disk-usage').textContent = `${data.disk_percent.toFixed(1)}%`;
        })
        .catch(error => {
            console.error('Error updating system info:', error);
        });
}

// Update connection status
function updateConnectionStatus(connected) {
    const statusIcon = document.getElementById('connection-status');
    const statusText = document.getElementById('connection-text');
    
    if (connected) {
        statusIcon.className = 'fas fa-circle text-success me-1';
        statusText.textContent = 'Connected';
    } else {
        statusIcon.className = 'fas fa-circle text-danger me-1';
        statusText.textContent = 'Disconnected';
    }
}

// Show loading modal
function showLoadingModal(message) {
    document.getElementById('loading-message').textContent = message;
    const modal = new bootstrap.Modal(document.getElementById('loadingModal'));
    modal.show();
}

// Hide loading modal
function hideLoadingModal() {
    const modal = bootstrap.Modal.getInstance(document.getElementById('loadingModal'));
    if (modal) {
        modal.hide();
    }
}

// Show toast notification
function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toast-container') || createToastContainer();
    
    const toast = document.createElement('div');
    toast.className = `toast show bg-${type === 'error' ? 'danger' : type} text-white`;
    toast.innerHTML = `
        <div class="toast-body">
            <i class="fas fa-${getToastIcon(type)} me-2"></i>
            ${message}
        </div>
    `;
    
    toastContainer.appendChild(toast);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        toast.remove();
    }, 5000);
}

// Create toast container
function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.style.cssText = 'position: fixed; top: 20px; right: 20px; z-index: 1050;';
    document.body.appendChild(container);
    return container;
}

// Get framework icon
function getFrameworkIcon(framework) {
    const icons = {
        'pytest': 'code',
        'robot': 'robot',
        'k6': 'tachometer-alt'
    };
    return icons[framework] || 'play';
}

// Get toast icon
function getToastIcon(type) {
    const icons = {
        'success': 'check-circle',
        'error': 'exclamation-circle',
        'warning': 'exclamation-triangle',
        'info': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// Format bytes
function formatBytes(bytes, decimals = 2) {
    if (bytes === 0) return '0 Bytes';
    
    const k = 1024;
    const dm = decimals < 0 ? 0 : decimals;
    const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
    
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    
    return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
} 