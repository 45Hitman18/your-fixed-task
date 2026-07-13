import json
from pathlib import Path

def test_total_requests():
    """Verify that the total_requests statistic is calculated correctly."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected 6 requests, got {data.get('total_requests')}"

def test_unique_ips():
    """Verify that the unique_ips statistic is calculated correctly."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"

def test_top_path():
    """Verify that the top_path (most popular request path) is correct."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    with open(report_path) as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected /index.html as top path, got {data.get('top_path')}"
