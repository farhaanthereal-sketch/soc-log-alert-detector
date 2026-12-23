
# soc-log-alert-detector

​Overview:A lightweight Python log-analysis tool for detecting brute-force authentication attempts and exporting alerts to `soc_alert_report.csv`.
## Live VirtualBox SOC Lab Validation

To validate this detector against real security events, I built an isolated host-only/internal network lab in Oracle VirtualBox (`192.168.10.0/24`):
- **Attacker:** Kali Linux (`192.168.10.254`)
- **Target:** Windows 10 (`192.168.10.101`)

### 1. Simulated SMB Brute-Force Attack (Kali Linux)
Executed 7 failed SMB authentication attempts against `fakeadmin` using `smbclient`:
![Kali SMB Attack](kali_attack.png)

### 2. Windows Security Event Log Capture (Event ID 4625)
Filtered Windows Event Viewer (`Windows Logs -> Security`) for Event ID `4625` (Audit Failure) and exported the results as `win_4625.csv`:
![Windows Event Viewer 4625](event_viewer_4625.png)

### 3. Automated Alert Detection (Python)
Parsed the exported logs using Python to flag the repeated failed logon attempts:
![Detector Output](detector_output.png)

### How to Run the Detector
```bash
python detector.py
```
