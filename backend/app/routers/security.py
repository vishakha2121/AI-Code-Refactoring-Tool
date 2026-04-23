from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Dict

from app.services.vulnerability_scanner import VulnerabilityScanner
from app.config import settings

router = APIRouter()

class SecurityScanRequest(BaseModel):
    code: str
    job_id: int

@router.post("/scan-vulnerabilities")
async def scan_vulnerabilities(request: SecurityScanRequest):
    """Detect security vulnerabilities in code"""
    try:
        scanner = VulnerabilityScanner()
        vulnerabilities = await scanner.scan(
            code=request.code,
            job_id=request.job_id
        )
        
        # Save report
        report_path = f"{settings.OUTPUT_DIR}/reports/vulnerabilities_job_{request.job_id}.json"
        import json
        with open(report_path, 'w') as f:
            json.dump(vulnerabilities, f, indent=2)
        
        # Count by severity
        severity_counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0, "CRITICAL": 0}
        for vuln in vulnerabilities:
            severity_counts[vuln.get("severity", "MEDIUM")] += 1
        
        return JSONResponse({
            "status": "success",
            "vulnerabilities": vulnerabilities,
            "summary": {
                "total": len(vulnerabilities),
                "by_severity": severity_counts,
                "report_path": report_path
            }
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Security scan failed: {str(e)}")

@router.get("/security/{job_id}/report")
async def get_security_report(job_id: int):
    """Get saved security report"""
    report_path = f"{settings.OUTPUT_DIR}/reports/vulnerabilities_job_{job_id}.json"
    if not os.path.exists(report_path):
        raise HTTPException(status_code=404, detail="Report not found")
    
    import json
    with open(report_path, 'r') as f:
        report = json.load(f)
    
    return JSONResponse(report)