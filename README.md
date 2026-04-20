# SecureBrowse Lite – URL & File Threat Detection System

**A modern Chrome Extension + Flask Backend** that scans URLs and files using the **VirusTotal API** and classifies them as **Safe**, **Suspicious**, or **Malicious**.

Built with clean architecture, MySQL database, and a beautiful dashboard.

---

## ✨ Features

- Scan current tab URL with one click
- File upload scanning (PDF, DOC, DOCX, EXE, ZIP, etc.)
- Real-time results with color-coded verdicts (Green/Yellow/Red)
- Persistent scan history in MySQL
- Professional Dashboard with statistics
- Clean, responsive Chrome Extension (Manifest V3)
- Proper input validation and error handling
- RESTful API

---

## 📁 Project Structure

```bash
SecureBrowse-Lite/
├── backend/                    # Flask Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   ├── services/
│   │   └── models/
│   ├── templates/
│   │   └── dashboard.html
│   ├── config.py
│   ├── run.py
│   └── .env
├── chrome-extension/           # Chrome Extension
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│   └── icons/                  # (optional)
└── README.md
```
## 🚀 How to Set Up and Run the Project
1. Prerequisites

- Python 3.10 or higher
- MySQL Server installed and running
- Google Chrome Browser

2. Backend Setup
- Go to project root
- cd SecureBrowse-Lite

### Setup Backend
``` bash
 cd backend
```

### Create virtual environment
``` bash
python -m venv venv
```
### Activate virtual environment
### On Linux/macOS:
source venv/bin/activate
### On Windows:
### venv\Scripts\activate

### Install dependencies
``` bash
pip install Flask requests python-dotenv flask-cors flask-sqlalchemy pymysql
```
## 3. Database Setup (MySQL)
Run the following commands in MySQL:
SQLCREATE DATABASE securebrowse_lite CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE USER 'securebrowse_user'@'localhost' IDENTIFIED BY 'YourStrongPassword123!';

GRANT ALL PRIVILEGES ON securebrowse_lite.* TO 'securebrowse_user'@'localhost';

FLUSH PRIVILEGES;
4. Configure .env File
Create a file named .env inside the backend/ folder and add:
envSECRET_KEY=super-secret-key-change-this-in-production

VT_API_KEY=your_virustotal_api_key_here

### MySQL Configuration
``` bash
DB_HOST=localhost
DB_USER=securebrowse_user
DB_PASSWORD=YourStrongPassword123!
DB_NAME=securebrowse_lite
Get your free VirusTotal API key from: https://www.virustotal.com/gui/my-apikey
5. Run the Backend
Bashcd backend


python run.py
The server will start at http://localhost:5000
Dashboard URL: http://localhost:5000/dashboard
```
Get your free VirusTotal API key from: https://www.virustotal.com/gui/my-apikey

## 5. Run the Backend
```Bash
 cd backend
 python run.py
```
The server will start at http://localhost:5000
<img width="1855" height="933" alt="image" src="https://github.com/user-attachments/assets/506fed54-4c8e-477c-9a56-772988cfb7b1" />
<img width="402" height="308" alt="image" src="https://github.com/user-attachments/assets/49d4e0d5-9186-4c99-a91f-9d6abea45467" />

## 6. Load Chrome Extension

Open Chrome and go to chrome://extensions/
Enable Developer mode (toggle at top right)
Click "Load unpacked"
Select the entire chrome-extension folder
The extension "SecureBrowse Lite" will appear

🧪 How to Use / Test

Start the Flask backend (python run.py)
Open any website in Chrome
Click the SecureBrowse Lite icon in the extensions toolbar
Click "Scan Current Tab URL"
Or click "Scan File" and upload a PDF/text file
Click "View Scan History" to open the full dashboard


## 📋 API Endpoints
- Method,Endpoint,Description
- POST,/api/scan-url,Scan a URL
- POST,/api/scan-file,Scan an uploaded file
- GET,/api/history,Get scan history as JSON
- GET,/dashboard,View beautiful web dashboard


## 🛠 Technologies Used
- Backend: Flask, SQLAlchemy, PyMySQL
- Frontend: Chrome Manifest V3, HTML, CSS, JavaScript
- Database: MySQL
- Threat Intelligence: VirusTotal API v3


## 📌 Future Improvements
- Auto-scan on page load
- Export history to CSV
- Dark mode support
- Charts and analytics
- Docker + Docker Compose support


Made with ❤️ for secure web browsing and learning




