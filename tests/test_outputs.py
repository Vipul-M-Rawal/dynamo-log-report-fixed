import json
import re
from collections import Counter
from pathlib import Path


def test_report_structure():
    """Success criterion 1: /app/report.json exists and contains valid JSON with total_requests, unique_ips, and top_path."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json not found"
    data = json.loads(report_path.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty lines in /app/access.log."""
    data = json.loads(Path("/app/report.json").read_text())
    log_lines = [
        line for line in Path("/app/access.log").read_text().splitlines() if line.strip()
    ]
    assert data["total_requests"] == len(log_lines)


def test_unique_ips():
    """Success criterion 3: unique_ips equals the count of distinct client IP addresses appearing in the log."""
    data = json.loads(Path("/app/report.json").read_text())
    ips = {
        line.split()[0]
        for line in Path("/app/access.log").read_text().splitlines()
        if line.strip()
    }
    assert data["unique_ips"] == len(ips)


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested URL path across all log entries."""
    data = json.loads(Path("/app/report.json").read_text())
    paths = Counter()
    for line in Path("/app/access.log").read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1
    assert data["top_path"] == paths.most_common(1)[0][0]
