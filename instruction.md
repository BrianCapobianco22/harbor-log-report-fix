# Create an access-log summary

The input file is located at `/app/access.log`.

Create `/app/report.json` containing a JSON object that satisfies all of the following criteria:

1. `total_requests` must equal the number of nonempty log lines.
2. `unique_ips` must equal the number of distinct client IP addresses in the first field of each log line.
3. `top_path` must equal the most frequently requested URL path.
4. The output must be valid JSON.
5. The output must contain exactly these three keys:
   - `total_requests`
   - `unique_ips`
   - `top_path`
6. Save the completed report at `/app/report.json`.
