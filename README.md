# SOC Log Alert Detector

```mermaid
flowchart LR
    A["Windows Event Logs<br/>(Exported Event ID 4625)"] --> B["Log Parser<br/>(Python Script)"]
    B --> C["Failed Logon Counter<br/>(Group by Source IP / User)"]
    C --> D{"Exceeds Brute-Force<br/>Threshold?"}
    D -->|"Yes"| E["Generate Alert Output<br/>(Timestamp · IP · Count)"]
    D -->|"No"| F["Ignore / Log Normal Event"]
```

A lightweight Python detection tool that parses **Linux SSH authentication logs (`auth.log`)** to identify repeated failed login attempts and flag potential brute-force attacks.

## Why I Built This
Simulated brute-force detection is a core Tier-1 SOC and Detection Engineering workflow. This tool demonstrates how raw SSH authentication logs can be parsed with regex, grouped by source IP and target username, evaluated against a failure threshold, and exported into a structured CSV alert report without relying on a full SIEM.

## How It Works
Linux SSH Auth Logs (`sample_auth.log`) → Python Regex Parser (Failed password attempts) → Threshold & Grouping Logic (IP + Username, >= 5 attempts) → Console Output + CSV Alert Report (`soc_alert_report.csv`)

## Quick Start
Clone the repository, enter the folder, and run the detector:

    git clone https://github.com/farhaanthereal-sketch/soc-log-alert-detector.git
    cd soc-log-alert-detector
    python detector.py

## Demo Output
![SOC Log Alert Detector Output](assets/demo-output.png)

## Tech Stack
- **Language:** Python 3 (`re`, `csv`, `collections`)
- **Log Source:** Linux SSH (`sshd` authentication logs)
- **Concepts:** Log Parsing, Regex Extraction, Brute-Force Detection, Threshold Alerting, SOC Workflows

## Next Steps / Roadmap
- [ ] Add command-line argument support (`argparse`) for custom log files and thresholds
- [ ] Add Windows Security Event Log (`Event ID 4625` / `win_4625.csv`) parsing support
- [ ] Map alert rules to MITRE ATT&CK (`T1110` — Brute Force)
