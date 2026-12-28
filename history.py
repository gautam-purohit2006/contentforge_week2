"""In-memory content history with JSON persistence."""
import json
from datetime import datetime, timezone
from pathlib import Path


class ContentHistory:
    def __init__(self, file_path: str = "history.json"):
        self.file_path = Path(file_path)
        self.entries = []

    def add(self, content_type: str, topic: str, output: str):
        entry = {
            "type": content_type,
            "topic": topic,
            "output": output,
            "timestamp": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        }
        self.entries.append(entry)
        # Save immediately as well as on exit, so an unexpected close won't lose work.
        self.save()

    def load(self):
        if not self.file_path.exists():
            self.entries = []
            return
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if isinstance(data, list):
                self.entries = [
                    item for item in data
                    if isinstance(item, dict)
                    and all(key in item for key in ("type", "topic", "output", "timestamp"))
                ]
            else:
                print("history.json has an unexpected format. Starting with empty history.")
                self.entries = []
        except (json.JSONDecodeError, OSError) as exc:
            print(f"Could not load history.json: {exc}")
            self.entries = []

    def save(self):
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(self.entries, file, indent=4, ensure_ascii=False)
        except OSError as exc:
            print(f"Could not save history: {exc}")

    def display(self):
        if not self.entries:
            print("\nNo content history yet.")
            return

        print(f"\nCONTENT HISTORY ({len(self.entries)} item(s))")
        print("=" * 58)
        for index, item in enumerate(self.entries, start=1):
            print(f"\n{index}. Type: {item['type']}")
            print(f"   Topic: {item['topic']}")
            print(f"   Time:  {item['timestamp']}")
            preview = item["output"].replace("\n", " ")
            if len(preview) > 220:
                preview = preview[:217] + "..."
            print(f"   Output: {preview}")
        print("=" * 58)
