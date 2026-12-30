# Analyzes some of the most common phonetic components of pictophonetic characters, 
# returning all characters with that component, and listing the pronunciation in pinyin
import json
from pathlib import Path
from collections import defaultdict, Counter

path = Path("data/makemeahanzi/dictionary.txt")

with open(path, encoding="utf-8") as f:
    records = [json.loads(line) for line in f if line.strip()]

families = defaultdict(list)

for r in records:
    etymology = r.get("etymology", {})

    if not isinstance(etymology, dict):
        continue

    if etymology.get("type") != "pictophonetic":
        continue

    phonetic = etymology.get("phonetic")
    pinyin = r.get("pinyin")

    if not phonetic or not pinyin:
        continue

    families[phonetic].append({
        "character": r["character"],
        "pinyin": pinyin[0]
    })

# How often does a family have multiple pronunciations?
mixed = 0
total = 0

for component, chars in families.items():
    if len(chars) < 2:
        continue

    total += 1
    pronunciations = {c["pinyin"] for c in chars}

    if len(pronunciations) > 1:
        mixed += 1

print("Families with at least 2 characters:", total)
print("Families with multiple pronunciations:", mixed)
print("Percentage:", round(mixed / total * 100, 2), "%")

# Inspect some of the largest families
print("\nExample families:")

for component, chars in sorted(
    families.items(),
    key=lambda x: len(x[1]),
    reverse=True
)[:10]:
    print(f"\n{component}:")
    print(", ".join(
        f"{c['character']} ({c['pinyin']})"
        for c in chars
    ))