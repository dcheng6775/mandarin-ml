# Runs a baseline test for predicting pronunciation of pictophonetic characters.
# Takes separate training and testing CSV files as inputs.
#
# We group training characters by their phonetic part, and take the
# most common pinyin pronunciation and tone as the prediction for
# all test characters with that phonetic.

import csv
from collections import defaultdict, Counter

# Ask the user for training and testing filenames
trainFile = "data/" + input("Enter training file name: ")
testFile = "data/" + input("Enter testing file name: ")

# Load training data
with open(trainFile, encoding="utf-8") as f:
    train = list(csv.DictReader(f))

# Load testing data
with open(testFile, encoding="utf-8") as f:
    test = list(csv.DictReader(f))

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

# Display results
print("\n--- Baseline Results ---")
print("Training examples:", len(train))
print("Testing examples:", n)
print("Covered test examples:", covered)
print("Coverage:", round(covered / n * 100, 2), "%")

if covered:
    print("Syllable accuracy:", round(syllable_correct / covered * 100, 2), "%")
    print("Tone accuracy:", round(tone_correct / covered * 100, 2), "%")
    print("Exact Pinyin accuracy:", round(exact_correct / covered * 100, 2), "%")