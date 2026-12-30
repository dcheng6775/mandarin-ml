# Explores the data in makemeahanzi's dictionary, analysing the types of characters (pictophonetic, pictographic, ideographic)
import json
from pathlib import Path
from collections import Counter

path = Path("data/makemeahanzi/dictionary.txt")

with open(path, encoding="utf-8") as f:
    records = [json.loads(line) for line in f if line.strip()]

print("Total records:", len(records))

# Count all etymology types, including missing values
etymology_types = Counter(
    r.get("etymology", {}).get("type", "missing")
    if isinstance(r.get("etymology"), dict)
    else "missing"
    for r in records
)

print("\nEtymology types:")
for name, count in etymology_types.most_common():
    print(f"{name}: {count}")

# Keep pictophonetic records
pictophonetic = [
    r for r in records
    if isinstance(r.get("etymology"), dict)
    and r["etymology"].get("type") == "pictophonetic"
]

print("\nPictophonetic records:", len(pictophonetic))

# Check whether required fields are available
fields = {
    "pinyin": lambda r: r.get("pinyin"),
    "phonetic": lambda r: r["etymology"].get("phonetic"),
    "radical": lambda r: r.get("radical"),
}

print("\nMissing fields:")
for field, getter in fields.items():
    missing = sum(not getter(r) for r in pictophonetic)
    print(f"{field}: {missing} ({missing / len(pictophonetic):.1%})")

# Check how many records have multiple pronunciations
multiple_readings = sum(
    len(r.get("pinyin", [])) > 1
    for r in pictophonetic
)

print("\nRecords with multiple readings:", multiple_readings)