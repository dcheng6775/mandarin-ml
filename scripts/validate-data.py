# Sanity check on data/characters.csv to ensure data is correctly imported

import csv
from collections import Counter

with open("data/characters.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print("Total rows:", len(rows))

# 1. Check tone distribution
tones = Counter(row["tone"] for row in rows)
print("\nTone distribution:")
for tone, count in sorted(tones.items()):
    print(f"Tone {tone}: {count}")

# 2. Check for unexpected tone values
invalid_tones = [
    row for row in rows
    if row["tone"] not in {"1", "2", "3", "4", "5"}
]
print("\nInvalid tones:", len(invalid_tones))

# 3. Check for empty fields
fields = ["character", "phonetic", "radical", "syllable", "tone"]

for field in fields:
    missing = sum(not row[field] for row in rows)
    print(f"Missing {field}: {missing}")

# 4. Check whether syllables still contain tone marks
marked = [
    row for row in rows
    if any(c in row["syllable"] for c in "āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ")
]
print("\nSyllables with remaining tone marks:", len(marked))

# 5. Check duplicate characters
characters = [row["character"] for row in rows]
print("Duplicate characters:", len(characters) - len(set(characters)))

# 6. Check feature diversity
print("Unique phonetic components:", len(set(r["phonetic"] for r in rows)))
print("Unique radicals:", len(set(r["radical"] for r in rows)))
print("Unique syllables:", len(set(r["syllable"] for r in rows)))
