# SOC Log Alert Detector

A lightweight Python detection tool that parses exported Windows Security Event logs to identify repeated failed logon attempts (**Event ID 4625**) and flag potential brute-force attacks.

## Why I Built This
Simulated brute-force detection is a core Tier-1 SOC and Detection Engineering workflow. This tool demonstrates how raw Windows authentication logs can be parsed, normalized, and evaluated against threshold-based alerting logic without relying on a full SIEM.

## How It Works
```text
Windows Security Logs (.csv / .evtx export)
        │
        ▼
  Python Log Parser
        │
        ▼
  Threshold & Grouping Logic (Event ID 4625 by Source IP)
        │
        ▼
  Console / Alert Output