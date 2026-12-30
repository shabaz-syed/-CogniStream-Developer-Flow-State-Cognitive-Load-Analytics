"""Demo GitHub event extractor. Replace sample records with authenticated API calls for production."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/raw/github/github_events.json"

def fetch_github_events():
    # Synthetic sample. Add GitHub App/OAuth API client here for real events.
    return [
        {"event_id":"GH001","developer_id":"DEV001","event_type":"commit","repository":"cognistream-app","timestamp":"2026-12-15T09:00:00Z","description":"Initial dashboard work","source":"GitHub"},
        {"event_id":"GH002","developer_id":"DEV001","event_type":"pull_request","repository":"cognistream-app","timestamp":"2026-12-15T10:30:00Z","description":"Opened a pull request","source":"GitHub"},
        {"event_id":"GH003","developer_id":"DEV002","event_type":"commit","repository":"cognistream-data","timestamp":"2026-12-15T11:15:00Z","description":"Updated data processing","source":"GitHub"}
    ]

def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(fetch_github_events(), indent=2), encoding="utf-8")
    print(f"Saved GitHub events to {OUTPUT}")

if __name__ == "__main__":
    main()
