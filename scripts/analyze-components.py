# analyzes the pictophonetic characters in makemeahanzi's dictionary. 
# Returns some of the most common phonetic components, and frequency distributions of phonetic components. 
import json
from pathlib import Path
from collections import Counter

path = Path("data/makemeahanzi/dictionary.txt")

with open(path, encoding="utf-8") as f:
    records = [json.loads(line) for line in f if line.strip()]

records = [
    r for r in records
    if isinstance(r.get("etymology"), dict)
    and r["etymology"].get("type") == "pictophonetic"
    and r["etymology"].get("phonetic")
]

components = Counter(
    r["etymology"]["phonetic"] for r in records
)

print("Usable records:", len(records))
print("Distinct phonetic components:", len(components))

print("\nTop 20 phonetic components:")
for component, count in components.most_common(20):
    print(f"{component}: {count}")

print("\nFrequency distribution:")
print("Appearing once:", sum(c == 1 for c in components.values()))
print("Appearing 2-5 times:", sum(2 <= c <= 5 for c in components.values()))
print("Appearing 6-20 times:", sum(6 <= c <= 20 for c in components.values()))
print("Appearing more than 20 times:", sum(c > 20 for c in components.values()))