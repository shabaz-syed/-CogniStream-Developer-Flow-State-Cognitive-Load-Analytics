"""Demo IDE activity extractor. Real VS Code telemetry can be sourced through ActivityWatch or an extension."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/raw/ide/ide_events.json"

def fetch_ide_events():
    # Synthetic sample. These records are not collected from a real developer machine.
    return [
        {"event_id":"IDE001","developer_id":"DEV001","event_type":"coding_session_start","application":"VS Code","project":"cognistream-app","timestamp":"2026-12-15T09:00:00Z","description":"Started coding session","source":"VS Code"},
        {"event_id":"IDE002","developer_id":"DEV001","event_type":"coding_session_end","application":"VS Code","project":"cognistream-app","timestamp":"2026-12-15T10:00:00Z","description":"Ended coding session","source":"VS Code"},
        {"event_id":"IDE003","developer_id":"DEV002","event_type":"coding_session_start","application":"VS Code","project":"cognistream-data","timestamp":"2026-12-15T11:00:00Z","description":"Started coding session","source":"VS Code"},
        {"event_id":"IDE004","developer_id":"DEV002","event_type":"coding_session_end","application":"VS Code","project":"cognistream-data","timestamp":"2026-12-15T12:30:00Z","description":"Ended coding session","source":"VS Code"}
    ]

def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(fetch_ide_events(), indent=2), encoding="utf-8")
    print(f"Saved IDE events to {OUTPUT}")

if __name__ == "__main__":
    main()
