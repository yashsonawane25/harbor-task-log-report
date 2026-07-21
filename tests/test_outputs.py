import json
from pathlib import Path


def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    with open(report_path) as f:
        return json.load(f)


def test_total_requests():
    """1. `total_requests`: The total number of requests in the log file."""
    data = load_report()
    assert "total_requests" in data, "total_requests key missing"
    assert data["total_requests"] == 6, f"Expected 6 total_requests, got {data['total_requests']}"


def test_unique_ips():
    """2. `unique_ips`: The total number of unique client IPs in the log file."""
    data = load_report()
    assert "unique_ips" in data, "unique_ips key missing"
    assert data["unique_ips"] == 3, f"Expected 3 unique_ips, got {data['unique_ips']}"


def test_top_path():
    """3. `top_path`: The most popular page path in the log file."""
    data = load_report()
    assert "top_path" in data, "top_path key missing"
    assert data["top_path"] == "/index.html", f"Expected /index.html, got {data['top_path']}"
