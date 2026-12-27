# SOC Log Alert Detector

A lightweight Python detection tool that parses **Linux SSH authentication logs (`auth.log`)** to identify repeated failed login attempts and flag potential brute-force attacks.

## Why I Built This
Simulated brute-force detection is a core Tier-1 SOC and Detection Engineering workflow. This tool demonstrates how raw SSH authentication logs can be parsed with regex, grouped by source IP and target username, evaluated against a failure threshold, and exported into a structured CSV alert report without relying on a full SIEM.

## How It Works
```text
Linux SSH Auth Logs (sample_auth.log)
        │
        ▼
  Python Regex Parser (Failed password attempts)
        │
        ▼
  Threshold & Grouping Logic (IP + Username, >= 5 attempts)
        │
        ▼
  Console Output + CSV Alert Report (soc_alert_report.csv)