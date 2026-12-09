import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "prices.json"


def load_records(path: Path = DATA_FILE) -> list[dict[str, Any]]:
    """Load all price observations from the JSON store."""
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_records(records: list[dict[str, Any]], path: Path = DATA_FILE) -> None:
    """Persist observations as readable JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def add_record(record: dict[str, Any], path: Path = DATA_FILE) -> None:
    records = load_records(path)
    records.append(record)
    save_records(records, path)
