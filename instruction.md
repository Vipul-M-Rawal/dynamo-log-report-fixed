There is an Apache-style access log at /app/access.log. Analyze the traffic and write a JSON summary report to /app/report.json.

The report must be a JSON object with exactly these keys:
- total_requests (integer): number of log entries
- unique_ips (integer): count of distinct client IP addresses
- top_path (string): the URL path requested most often

Success criteria:
1. /app/report.json exists and contains valid JSON with total_requests, unique_ips, and top_path.
2. total_requests equals the number of non-empty lines in /app/access.log.
3. unique_ips equals the count of distinct client IP addresses appearing in the log.
4. top_path is the most frequently requested URL path across all log entries.
