from pathlib import Path

LOG_DIR = Path("notes")

def collect_entries():
    return [p for p in LOG_DIR.rglob("*.md")]


if __name__ == "__main__":
    entries = collect_entries()
    print(f"Found {len(entries)} markdown entries for review.")
