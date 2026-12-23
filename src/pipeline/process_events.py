
import json
from pathlib import Path
from datetime import datetime

import polars as pl

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def load_events():
    events = []

    files = [
        RAW_DIR / "github" / "github_events.json",
        RAW_DIR / "slack" / "slack_events.json",
        RAW_DIR / "ide" / "ide_events.json",
    ]

    for file in files:
        if not file.exists():
            raise FileNotFoundError(f"Missing input file: {file}")

        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        events.extend(data)

    return events


def process():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    events = load_events()

    # Parse ISO timestamps safely
    timestamps = []

    for event in events:
        value = event.get("timestamp")

        if value:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            timestamps.append(parsed)
        else:
            timestamps.append(None)

    df = pl.DataFrame(events, infer_schema_length=None)

    # Replace the original timestamp column with parsed values
    df = df.with_columns(
        pl.Series(
            "timestamp",
            timestamps,
            dtype=pl.Datetime("us", time_zone="UTC")
        )
    )

    df = df.sort("timestamp")

    output = PROCESSED_DIR / "unified_developer_events.parquet"
    df.write_parquet(output)

    print("Unified dataset created:", output)
    print("Dataset shape:", df.shape)
    print("Null timestamps:", df["timestamp"].null_count())

    return df


if __name__ == "__main__":
    process()
