# Runs a baseline test for predicting pronunciation of pictophonetic characters. 
# 80% of valid pictophonetic characters from data/characters.csv are used as a training set. 
# We group them by their phonetic part, and take the most common pinyin pronunciation and tone and set that as the prediction for all characters with that phonetic
# We check the accuracy of this prediction system on the 20% of the pictophonetic characters we are using for testing. 

import csv
import random
from collections import defaultdict, Counter

random.seed(17)

with open("data/characters.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

# Split into training and testing data.
random.shuffle(rows)

split = int(len(rows) * 0.8)
train = rows[:split]
test = rows[split:]

# Learn pronunciation patterns from training data only.
families = defaultdict(list)

for row in train:
    families[row["phonetic"]].append(row)

syllable_predictions = {}
tone_predictions = {}

for phonetic, members in families.items():
    syllable_predictions[phonetic] = Counter(
        r["syllable"] for r in members
    ).most_common(1)[0][0]

    tone_predictions[phonetic] = Counter(
        r["tone"] for r in members
    ).most_common(1)[0][0]

# Evaluate on test data.
syllable_correct = 0
tone_correct = 0
exact_correct = 0
covered = 0

for row in test:
    phonetic = row["phonetic"]

    if phonetic not in syllable_predictions:
        continue

    covered += 1

    pred_syllable = syllable_predictions[phonetic]
    pred_tone = tone_predictions[phonetic]

    syllable_correct += pred_syllable == row["syllable"]
    tone_correct += pred_tone == row["tone"]

    exact_correct += (
        pred_syllable == row["syllable"]
        and pred_tone == row["tone"]
    )

n = len(test)

print("Training examples:", len(train))
print("Testing examples:", n)
print("Covered test examples:", covered)
print("Coverage:", round(covered / n * 100, 2), "%")

if covered:
    print("Syllable accuracy:", round(syllable_correct / covered * 100, 2), "%")
    print("Tone accuracy:", round(tone_correct / covered * 100, 2), "%")
    print("Exact Pinyin accuracy:", round(exact_correct / covered * 100, 2), "%")
