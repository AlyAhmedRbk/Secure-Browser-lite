# backend/app/services/virustotal_service.py
import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

class VirusTotalService:
    """Service layer for all VirusTotal API interactions (v3)"""
    
    BASE_URL = "https://www.virustotal.com/api/v3"
    
    def __init__(self):
        self.api_key = os.getenv("VT_API_KEY")
        if not self.api_key:
            raise ValueError("VT_API_KEY not found in .env file")
        
        self.headers = {
            "x-apikey": self.api_key,
            "User-Agent": "SecureBrowse-Lite/1.0"
        }
    
    def _make_request(self, method: str, endpoint: str, **kwargs):
        """Helper to make HTTP requests with error handling"""
        url = f"{self.BASE_URL}{endpoint}"
        try:
            response = requests.request(method, url, headers=self.headers, **kwargs)
            response.raise_for_status()  # Raises error for 4xx/5xx responses
            return response.json()
        except requests.exceptions.HTTPError as e:
            error_msg = response.text if 'response' in locals() else str(e)
            raise Exception(f"VirusTotal API error: {error_msg}") from e
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error contacting VirusTotal: {str(e)}") from e
    
    def scan_url(self, url: str, max_wait: int = 30):
        """Scan a URL and return simplified result"""
        # Step 1: Submit URL for scanning
        payload = {"url": url}
        submit_response = self._make_request("POST", "/urls", data=payload)
        
        analysis_id = submit_response["data"]["id"]
        
        # Step 2: Poll for analysis result (VirusTotal needs time to scan)
        for _ in range(max_wait // 3):  # Poll every 3 seconds
            time.sleep(3)
            analysis = self._make_request("GET", f"/analyses/{analysis_id}")
            
            stats = analysis["data"]["attributes"]["stats"]
            status = analysis["data"]["attributes"]["status"]
            
            if status == "completed":
                return self._simplify_result(stats, url, "url")
        
        # Timeout case
        raise Exception("VirusTotal scan timed out. Try again later.")
    
    def scan_file(self, file_obj, max_wait: int = 40):
        """Scan an uploaded file (PDF, EXE, DOC, etc.)"""
        # Step 1: Upload file
        files = {"file": file_obj}
        upload_response = self._make_request("POST", "/files", files=files)
        
        analysis_id = upload_response["data"]["id"]
        
        # Step 2: Poll for analysis result
        for _ in range(max_wait // 4):  # Poll every 4 seconds for files (slower)
            time.sleep(4)
            analysis = self._make_request("GET", f"/analyses/{analysis_id}")
            
            stats = analysis["data"]["attributes"]["stats"]
            status = analysis["data"]["attributes"]["status"]
            
            if status == "completed":
                # Use original filename for display
                filename = file_obj.filename if hasattr(file_obj, 'filename') else "uploaded_file"
                return self._simplify_result(stats, filename, "file")
        
        raise Exception("VirusTotal file scan timed out.")
    
    def _simplify_result(self, stats: dict, input_value: str, scan_type: str):
        """Convert raw stats into clean, user-friendly result"""
        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)
        harmless = stats.get("harmless", 0)
        undetected = stats.get("undetected", 0)
        
        total_scanners = malicious + suspicious + harmless + undetected
        
        # Simple scoring logic (you can make this more sophisticated later)
        if malicious >= 3 or (malicious >= 1 and suspicious >= 2):
            verdict = "Malicious"
            color = "red"
            score = 90  # High risk
        elif malicious >= 1 or suspicious >= 3:
            verdict = "Suspicious"
            color = "yellow"
            score = 60
        else:
            verdict = "Safe"
            color = "green"
            score = 10
        
        return {
            "status": "success",
            "verdict": verdict,
            "color": color,
            "score": score,
            "details": {
                "malicious": malicious,
                "suspicious": suspicious,
                "harmless": harmless,
                "undetected": undetected,
                "total_scanners": total_scanners
            },
            "input": input_value,
            "type": scan_type,
            "timestamp": time.time()
        }