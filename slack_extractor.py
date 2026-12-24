"""Demo Slack event extractor. Replace sample records with Slack Events API integration for production."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/raw/slack/slack_events.json"

def fetch_slack_events():
    # Synthetic sample. Real integration requires a Slack app and appropriate scopes.
    return [
        {"event_id":"SL001","developer_id":"DEV001","event_type":"message","channel":"team-development","notification_type":"direct_message","timestamp":"2026-12-15T09:20:00Z","description":"Team message","source":"Slack"},
        {"event_id":"SL002","developer_id":"DEV001","event_type":"notification","channel":"ci-cd-alerts","notification_type":"automated_alert","timestamp":"2026-12-15T09:45:00Z","description":"CI/CD notification","source":"Slack"},
        {"event_id":"SL003","developer_id":"DEV002","event_type":"message","channel":"team-development","notification_type":"team_message","timestamp":"2026-12-15T11:30:00Z","description":"Team update","source":"Slack"}
    ]

def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(fetch_slack_events(), indent=2), encoding="utf-8")
    print(f"Saved Slack events to {OUTPUT}")

if __name__ == "__main__":
    main()
