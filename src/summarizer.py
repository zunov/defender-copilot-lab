from datetime import datetime
from src.mitre_remediation import get_remediation

def generate_summary(alerts):
    summary = f"# 🔴 High-Severity Incident Summary\n"
    summary += f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n\n"
    
    for i, alert in enumerate(alerts, 1):
        tactic = alert['Tactics'][0] if alert['Tactics'] else "Unknown"
        summary += f"## {i}. [{alert['TimeGenerated'][:10]} {alert['TimeGenerated'][11:19]}] **{alert['AlertName']}**\n"
        summary += f"- **Device**: {alert['DeviceName']}\n"
        summary += f"- **Tactic**: {tactic} ({alert['TechniqueId']})\n"
        summary += f"- **Actor**: {alert['Actor']}\n"
        summary += f"- **Action**: {get_remediation(tactic)}\n\n"
    
    return summary
