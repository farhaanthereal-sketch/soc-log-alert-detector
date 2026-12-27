import re
import csv
from collections import Counter

LOG_FILE = "sample_auth.log"
REPORT_FILE = "soc_alert_report.csv"
THRESHOLD = 5  # Failed attempts before alerting

# Matches standard Linux SSH "Failed password ... from <IP>" lines
FAILED_PATTERN = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)")

attempts = Counter()

with open(LOG_FILE, "r", encoding="utf-8") as f:
    for line in f:
        match = FAILED_PATTERN.search(line)
        if match:
            user, ip = match.groups()
            attempts[(ip, user)] += 1

alerts = []
for (ip, user), count in attempts.most_common():
    if count >= THRESHOLD:
        alerts.append({
            "source_ip": ip,
            "target_user": user,
            "failed_attempts": count,
            "severity": "HIGH" if count >= 10 else "MEDIUM",
            "alert_type": "Potential Brute Force"
        })

with open(REPORT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["source_ip", "target_user", "failed_attempts", "severity", "alert_type"])
    writer.writeheader()
    writer.writerows(alerts)

print(f"[+] Scan complete. {len(alerts)} alert(s) written to {REPORT_FILE}.")
for a in alerts:
    print(f"    -> [{a['severity']}] {a['source_ip']} targeted '{a['target_user']}' ({a['failed_attempts']} failed attempts)")
