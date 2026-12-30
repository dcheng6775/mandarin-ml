# Prepares data from makemeahanzi and sends into data/characters.csv

import json
import csv
from pathlib import Path

INPUT_PATH = Path("data/makemeahanzi/dictionary.txt")
OUTPUT_PATH = Path("data/characters.csv")



import unicodedata


import unicodedata

def split_pinyin(pinyin):
    """Separate tone-marked Pinyin into an unaccented syllable and tone."""

    tone_marks = {
        "\u0304": 1,  # Macron
        "\u0301": 2,  # Acute
        "\u030c": 3,  # Caron
        "\u0300": 4,  # Grave
    }

    normalized = unicodedata.normalize("NFD", pinyin)

    syllable = ""
    tone = 5

    for char in normalized:
        if char in tone_marks:
            tone = tone_marks[char]
        elif char == "\u0308":
            # Diaeresis: u becomes ü
            syllable = syllable[:-1] + "ü"
        elif unicodedata.combining(char):
            continue
        else:
            syllable += char

    return syllable, tone




with open(INPUT_PATH, encoding="utf-8") as f:
    records = [json.loads(line) for line in f if line.strip()]

rows = []

for r in records:
    etymology = r.get("etymology", {})

    if not isinstance(etymology, dict):
        continue

    if etymology.get("type") != "pictophonetic":
        continue

    phonetic = etymology.get("phonetic")
    radical = r.get("radical")
    readings = r.get("pinyin")

    if not phonetic or not radical or not readings:
        continue

    # For now, exclude characters with multiple readings.
    if len(readings) != 1:
        continue

    syllable, tone = split_pinyin(readings[0])

    if syllable is None:
        continue

    rows.append({
        "character": r["character"],
        "phonetic": phonetic,
        "radical": radical,
        "syllable": syllable,
        "tone": tone,
    })

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "character", "phonetic", "radical", "syllable", "tone"
    ])
    writer.writeheader()
    writer.writerows(rows)

print("Total usable examples:", len(rows))
print("Saved to:", OUTPUT_PATH)
