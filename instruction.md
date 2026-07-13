Analyze the Apache-style access log file located at `/app/access.log` and summarize the traffic by computing the following statistics:
1. The total number of requests in the log file (saved to key "total_requests").
2. The number of unique client IP addresses involved (saved to key "unique_ips").
3. The most popular request path (saved to key "top_path").

Write these findings in JSON format to `/app/report.json` with the exact keys: "total_requests" (integer), "unique_ips" (integer), and "top_path" (string).
