// chrome-extension/popup.js
const BACKEND_URL = "http://localhost:5000/api";

let currentResult = null;

// Helper to show result with color
function showResult(data) {
  const resultDiv = document.getElementById('result');
  resultDiv.style.display = 'block';
  
  let colorClass = '';
  if (data.verdict === 'Safe') colorClass = 'safe';
  else if (data.verdict === 'Suspicious') colorClass = 'suspicious';
  else if (data.verdict === 'Malicious') colorClass = 'malicious';
  
  resultDiv.className = `result ${colorClass}`;
  resultDiv.innerHTML = `
    <strong>${data.verdict}</strong><br>
    <small>Score: ${data.score}/100</small><br>
    <small>${data.input}</small>
  `;
  
  currentResult = data;
}

// Show loading
function showLoading(msg) {
  document.getElementById('status').innerHTML = `
    <span class="loading"></span> ${msg}
  `;
}

function clearStatus() {
  document.getElementById('status').innerHTML = '';
}

// Scan Current Tab URL
document.getElementById('scanCurrentBtn').addEventListener('click', async () => {
  clearStatus();
  showLoading('Scanning current page...');
  
  try {
    const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
    const currentUrl = tabs[0].url;
    
    if (!currentUrl.startsWith('http')) {
      throw new Error('Only HTTP/HTTPS pages can be scanned');
    }
    
    const response = await fetch(`${BACKEND_URL}/scan-url`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url: currentUrl })
    });
    
    const data = await response.json();
    
    if (data.status === 'success') {
      showResult(data);
      clearStatus();
    } else {
      throw new Error(data.message || 'Scan failed');
    }
  } catch (error) {
    document.getElementById('status').innerHTML = `<span class="error">Error: ${error.message}</span>`;
  }
});

// File Upload
document.getElementById('uploadBtn').addEventListener('click', () => {
  document.getElementById('fileInput').click();
});

document.getElementById('fileInput').addEventListener('change', async (event) => {
  const file = event.target.files[0];
  if (!file) return;
  
  clearStatus();
  showLoading(`Scanning file: ${file.name}...`);
  
  try {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await fetch(`${BACKEND_URL}/scan-file`, {
      method: 'POST',
      body: formData
    });
    
    const data = await response.json();
    
    if (data.status === 'success') {
      showResult(data);
      clearStatus();
    } else {
      throw new Error(data.message || 'File scan failed');
    }
  } catch (error) {
    document.getElementById('status').innerHTML = `<span class="error">Error: ${error.message}</span>`;
  }
  
  // Reset file input
  event.target.value = '';
});

// View History (opens in new tab)
document.getElementById('viewHistoryBtn').addEventListener('click', () => {
  chrome.tabs.create({ url: `${BACKEND_URL.replace('/api', '')}/history` });
});