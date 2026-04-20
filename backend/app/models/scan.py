# backend/app/models/scan.py
from datetime import datetime
from app import db  # Will be created in __init__.py

class Scan(db.Model):
    """Model for storing scan history"""
    __tablename__ = 'scans'
    
    id = db.Column(db.Integer, primary_key=True)
    scan_type = db.Column(db.String(10), nullable=False)  # 'url' or 'file'
    input_value = db.Column(db.Text, nullable=False)      # URL or filename
    verdict = db.Column(db.String(20), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    malicious = db.Column(db.Integer, default=0)
    suspicious = db.Column(db.Integer, default=0)
    harmless = db.Column(db.Integer, default=0)
    undetected = db.Column(db.Integer, default=0)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to JSON-friendly dictionary"""
        return {
            "id": self.id,
            "type": self.scan_type,
            "input": self.input_value,
            "verdict": self.verdict,
            "score": self.score,
            "details": {
                "malicious": self.malicious,
                "suspicious": self.suspicious,
                "harmless": self.harmless,
                "undetected": self.undetected
            },
            "timestamp": self.timestamp.isoformat()
        }