// API Connector for MegaAI Backend
// Connects HTML/CSS/JS frontend with Flask Python backend

const API_BASE_URL = 'http://localhost:5000/api';

// ============================================
// UTILITY FUNCTIONS
// ============================================

function showLoading(buttonElement) {
    buttonElement.disabled = true;
    buttonElement.innerHTML = '<span class="loading"></span> Processing...';
}

function hideLoading(buttonElement, originalText) {
    buttonElement.disabled = false;
    buttonElement.innerHTML = originalText;
}

function showResult(elementId, message, type = 'success') {
    const resultElement = document.getElementById(elementId);
    resultElement.className = `result-box show ${type}`;
    resultElement.innerHTML = message;
    
    // Scroll to result
    resultElement.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function getFormData(formElement) {
    const formData = new FormData(formElement);
    const data = {};
    for (let [key, value] of formData.entries()) {
        data[key] = value;
    }
    return data;
}

// ============================================
// API CALL FUNCTIONS
// ============================================

async function callAPI(endpoint, method = 'POST', data = null) {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            }
        };
        
        if (data && method === 'POST') {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const result = await response.json();
        
        if (!response.ok) {
            throw new Error(result.error || 'API request failed');
        }
        
        return result;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

async function uploadFile(endpoint, formData) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (!response.ok) {
            throw new Error(result.error || 'File upload failed');
        }
        
        return result;
    } catch (error) {
        console.error('Upload Error:', error);
        throw error;
    }
}

// ============================================
// DIABETES PREDICTION
// ============================================

document.getElementById('diabetesForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const button = e.target.querySelector('button');
    const originalText = button.innerHTML;
    
    try {
        showLoading(button);
        const data = getFormData(e.target);
        const result = await callAPI('/health/diabetes', 'POST', data);
        
        if (result.success) {
            const type = result.prediction === 1 ? 'danger' : 'success';
            const icon = result.prediction === 1 ? '⚠️' : '✅';
            
            showResult('diabetesResult', `
                <h3>${icon} ${result.result}</h3>
                <p>${result.message}</p>
                <p style="margin-top: 1rem; font-size: 0.875rem; color: var(--text-secondary);">
                    This prediction is for educational purposes only. Always consult healthcare professionals.
                </p>
            `, type);
        }
    } catch (error) {
        showResult('diabetesResult', `
            <h3>❌ Error</h3>
            <p>${error.message}</p>
        `, 'danger');
    } finally {
        hideLoading(button, originalText);
    }
});

// ============================================
// BMI CALCULATOR
// ============================================

document.getElementById('bmiForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const button = e.target.querySelector('button');
    const originalText = button.innerHTML;
    
    try {
        showLoading(button);
        const data = getFormData(e.target);
        const result = await callAPI('/health/bmi', 'POST', data);
        
        if (result.success) {
            let type = 'success';
            if (result.category === 'Underweight' || result.category === 'Obese') {
                type = 'warning';
            } else if (result.category === 'Overweight') {
                type = 'warning';
            }
            
            showResult('bmiResult', `
                <div class="metric-display">
                    <div class="metric">
                        <div class="metric-value">${result.bmi}</div>
                        <div class="metric-label">BMI</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value">${result.category}</div>
                        <div class="metric-label">Category</div>
                    </div>
                </div>
                <p style="margin-top: 1rem;">
                    <strong>Ideal Weight Range:</strong> ${result.idealRange}
                </p>
            `, type);
        }
    } catch (error) {
        showResult('bmiResult', `
            <h3>❌ Error</h3>
            <p>${error.message}</p>
        `, 'danger');
    } finally {
        hideLoading(button, originalText);
    }
});

// ============================================
// BUDGET PLANNER
// ============================================

document.getElementById('budgetForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const button = e.target.querySelector('button');
    const originalText = button.innerHTML;
    
    try {
        showLoading(button);
        const data = getFormData(e.target);
        const result = await callAPI('/finance/budget', 'POST', data);
        
        if (result.success) {
            let type = 'success';
            if (result.savingsRate < 0) {
                type = 'danger';
            } else if (result.savingsRate < 10) {
                type = 'warning';
            }
            
            showResult('budgetResult', `
                <div class="metric-display">
                    <div class="metric">
                        <div class="metric-value">₹${result.totalExpenses.toLocaleString()}</div>
                        <div class="metric-label">Total Expenses</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value">₹${result.remaining.toLocaleString()}</div>
                        <div class="metric-label">Remaining</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value">${result.savingsRate}%</div>
                        <div class="metric-label">Savings Rate</div>
                    </div>
                </div>
                <p style="margin-top: 1.5rem;">
                    <strong>💡 Advice:</strong> ${result.advice}
                </p>
            `, type);
        }
    } catch (error) {
        showResult('budgetResult', `
            <h3>❌ Error</h3>
            <p>${error.message}</p>
        `, 'danger');
    } finally {
        hideLoading(button, originalText);
    }
});

// ============================================
// INVESTMENT CALCULATOR
// ============================================

document.getElementById('investmentForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const button = e.target.querySelector('button');
    const originalText = button.innerHTML;
    
    try {
        showLoading(button);
        const data = getFormData(e.target);
        const result = await callAPI('/finance/investment', 'POST', data);
        
        if (result.success) {
            showResult('investmentResult', `
                <div class="metric-display">
                    <div class="metric">
                        <div class="metric-value">₹${result.totalInvested.toLocaleString()}</div>
                        <div class="metric-label">Total Invested</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value">₹${result.estimatedGains.toLocaleString()}</div>
                        <div class="metric-label">Estimated Gains</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value">₹${result.futureValue.toLocaleString()}</div>
                        <div class="metric-label">Future Value</div>
                    </div>
                </div>
                <p style="margin-top: 1.5rem; font-size: 0.875rem; color: var(--text-secondary);">
                    This is a simplified compound interest model. Actual returns may vary.
                </p>
            `, 'success');
        }
    } catch (error) {
        showResult('investmentResult', `
            <h3>❌ Error</h3>
            <p>${error.message}</p>
        `, 'danger');
    } finally {
        hideLoading(button, originalText);
    }
});

// ============================================
// SPAM DETECTION
// ============================================

document.getElementById('spamForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const button = e.target.querySelector('button');
    const originalText = button.innerHTML;
    
    try {
        showLoading(button);
        const data = getFormData(e.target);
        
        if (!data.message.trim()) {
            throw new Error('Please enter a message');
        }
        
        const result = await callAPI('/spam/detect', 'POST', data);
        
        if (result.success) {
            const type = result.prediction === 1 ? 'danger' : 'success';
            const icon = result.prediction === 1 ? '🚨' : '✅';
            
            showResult('spamResult', `
                <h3>${icon} ${result.result}</h3>
                <p><strong>Confidence:</strong> ${result.confidence.toFixed(2)}%</p>
                <p style="margin-top: 1rem; font-size: 0.875rem; color: var(--text-secondary);">
                    This classification is based on machine learning analysis of message patterns.
                </p>
            `, type);
        }
    } catch (error) {
        showResult('spamResult', `
            <h3>❌ Error</h3>
            <p>${error.message}</p>
        `, 'danger');
    } finally {
        hideLoading(button, originalText);
    }
});

// ============================================
// RESUME SCREENING
// ============================================

document.getElementById('resumeForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const button = e.target.querySelector('button');
    const originalText = button.innerHTML;
    
    try {
        showLoading(button);
        
        const fileInput = document.getElementById('resumeFile');
        if (!fileInput.files.length) {
            throw new Error('Please select a resume file');
        }
        
        const formData = new FormData();
        formData.append('file', fileInput.files[0]);
        
        const result = await uploadFile('/resume/analyze', formData);
        
        if (result.success) {
            let scoreType = 'success';
            if (result.atsScore < 60) {
                scoreType = 'warning';
            } else if (result.atsScore < 40) {
                scoreType = 'danger';
            }
            
            const skillsList = result.skills.length > 0 
                ? result.skills.join(', ') 
                : 'No specific skills detected';
            
            showResult('resumeResult', `
                <h1 style="text-align: center; font-size: 2.5rem; margin-bottom: 1rem; color: var(--primary-color);">${result.jobCategory}</h1>
                <h3 style="text-align: center; margin-bottom: 2rem; color: var(--text-secondary);">Predicted Job Category</h3>
                
                <div class="metric-display">
                    <div class="metric">
                        <div class="metric-value">${result.atsScore}/100</div>
                        <div class="metric-label">ATS Score</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value">${result.skillCount}</div>
                        <div class="metric-label">Skills Found</div>
                    </div>
                </div>
                
                <div style="text-align: center; margin-top: 2rem;">
                    <p><strong>Top Skills:</strong> ${skillsList.substring(0, 150)}${skillsList.length > 150 ? '...' : ''}</p>
                </div>
            `, scoreType);
        }
    } catch (error) {
        showResult('resumeResult', `
            <h3>❌ Error</h3>
            <p>${error.message}</p>
        `, 'danger');
    } finally {
        hideLoading(button, originalText);
    }
});

// ============================================
// FILE UPLOAD FEEDBACK
// ============================================

document.getElementById('resumeFile').addEventListener('change', (e) => {
    const fileName = e.target.files[0]?.name;
    if (fileName) {
        const uploadDiv = document.querySelector('.file-upload');
        uploadDiv.innerHTML = `
            <p>📄 Selected: <strong>${fileName}</strong></p>
            <p style="font-size: 0.875rem; color: var(--text-secondary); margin-top: 0.5rem;">
                Click submit to analyze
            </p>
        `;
    }
});

// ============================================
// CHECK API HEALTH ON LOAD
// ============================================

window.addEventListener('load', async () => {
    try {
        const response = await fetch(`${API_BASE_URL.replace('/api', '')}/api/health`);
        const result = await response.json();
        
        if (result.status === 'healthy') {
            console.log('✓ API Server Connected');
            console.log('Models Status:', result.models_loaded);
        }
    } catch (error) {
        console.warn('⚠️ API Server not connected. Please start the Flask server.');
        console.warn('Run: python api_server.py');
    }
});

console.log('%c🤖 MegaAI Frontend Ready', 'color: #667eea; font-size: 16px; font-weight: bold;');
console.log('%cAPI Endpoint: ' + API_BASE_URL, 'color: #8b5cf6; font-size: 12px;');
