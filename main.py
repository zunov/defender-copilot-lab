from src.kql_executor import run_kql_query
from src.summarizer import generate_summary

def main():
    print("🔍 Fetching high-severity incidents from Defender XDR (simulated)...")
    alerts = run_kql_query()
    
    if not alerts:
        print("No alerts found or data load failed.")
        return
    
    summary = generate_summary(alerts)
    
    # Save to report
    with open("reports/incident_summary.md", "w", encoding="utf-8") as f:
        f.write(summary)
    
    print("✅ Summary generated!")
    print("📄 View reports/incident_summary.md")

if __name__ == "__main__":
    main()
