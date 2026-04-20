# backend/test_virustotal.py  (temporary test file - you can delete later)
from app.services.virustotal_service import VirusTotalService

vt = VirusTotalService()

print("Testing URL scan...")
try:
    result = vt.scan_url("https://www.google.com")  # Should be Safe
    print("URL Result:", result["verdict"])
except Exception as e:
    print("Error:", e)

print("\nTesting a known suspicious-looking URL (use carefully)...")
# Example: Do NOT use real malicious URLs in production without permission
# result2 = vt.scan_url("https://www.eicar.org/download/eicar.com.txt")  # Test file