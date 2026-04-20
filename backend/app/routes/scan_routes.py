# backend/app/routes/scan_routes.py
from flask import Blueprint, request, jsonify
from app.services.virustotal_service import VirusTotalService
from app.models.scan import Scan
from app import db
import os

scan_bp = Blueprint('scan', __name__)
vt_service = VirusTotalService()

@scan_bp.route('/scan-url', methods=['POST'])
def scan_url():
    try:
        data = request.get_json()
        if not data or 'url' not in data:
            return jsonify({"status": "error", "message": "Missing 'url' field"}), 400
        
        url = data['url'].strip()
        if not url.startswith(('http://', 'https://')):
            return jsonify({"status": "error", "message": "Invalid URL format"}), 400

        result = vt_service.scan_url(url)
        
        # Save to database
        scan = Scan(
            scan_type="url",
            input_value=url,
            verdict=result["verdict"],
            score=result["score"],
            malicious=result["details"]["malicious"],
            suspicious=result["details"]["suspicious"],
            harmless=result["details"]["harmless"],
            undetected=result["details"]["undetected"]
        )
        db.session.add(scan)
        db.session.commit()
        
        return jsonify(result), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500


@scan_bp.route('/scan-file', methods=['POST'])
def scan_file():
    try:
        if 'file' not in request.files:
            return jsonify({"status": "error", "message": "No file part"}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({"status": "error", "message": "No selected file"}), 400
        
        # Save scan result
        result = vt_service.scan_file(file)
        
        scan = Scan(
            scan_type="file",
            input_value=file.filename,
            verdict=result["verdict"],
            score=result["score"],
            malicious=result["details"]["malicious"],
            suspicious=result["details"]["suspicious"],
            harmless=result["details"]["harmless"],
            undetected=result["details"]["undetected"]
        )
        db.session.add(scan)
        db.session.commit()
        
        return jsonify(result), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"status": "error", "message": str(e)}), 500


@scan_bp.route('/history', methods=['GET'])
def get_history():
    """Return last 50 scans"""
    try:
        scans = Scan.query.order_by(Scan.timestamp.desc()).limit(50).all()
        return jsonify({
            "status": "success",
            "total": len(scans),
            "scans": [scan.to_dict() for scan in scans]
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500