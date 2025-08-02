import json
import os

def run_kql_query():
    """Simulates running KQL against Defender XDR"""
    # Get the directory where this script is located
    current_dir = os.path.dirname(__file__)
    # Go up one level, then into data/
    data_path = os.path.join(current_dir, "..", "data", "mock_alerts.json")

    try:
        with open(data_path, "r") as f:
            data = json.load(f)
        print("[✅] KQL Query executed successfully (mocked).")
        return data
    except Exception as e:
        print(f"[❌] Failed to load mock data: {e}")
        return []