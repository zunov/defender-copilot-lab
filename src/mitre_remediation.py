def get_remediation(tactic):
    remediation_map = {
        "Execution": "Isolate host, check for encoded commands, audit PowerShell logs.",
        "Credential Access": "Enforce MFA, reset passwords, block suspicious IPs.",
        "Persistence": "Review startup programs, check registry run keys.",
        "Privilege Escalation": "Audit admin accounts, apply least privilege.",
        "Defense Evasion": "Check for disabled logging, update EDR agents.",
        "Discovery": "Review network scans, limit unnecessary access.",
        "Lateral Movement": "Segment network, disable unused SMB/RDP.",
        "Collection": "Identify data staging, monitor clipboard access.",
        "Exfiltration": "Monitor large outbound transfers, block suspicious domains.",
        "Command and Control": "Block C2 IPs, enable DNS logging."
    }
    return remediation_map.get(tactic, "Investigate further and contain device.")
