
# Runs a baseline test for predicting pronunciation of pictophonetic characters.
# Groups training characters by their phonetic component and predicts
# the most common syllable and tone for each phonetic family.
# For unseen phonetic families, uses the global majority syllable and tone.

import csv
from collections import defaultdict, Counter
import pandas as pd

def main():

    # Ask the user for training and testing filenames
    print("Note: Enter filenames relative to the project root folder.")

    trainFile = "data/" + input("Enter training file name: ")
    testFile = "data/" + input("Enter testing file name: ")

    # Load training data
    with open(trainFile, encoding="utf-8") as f:
        train = list(csv.DictReader(f))

    # Load testing data
    with open(testFile, encoding="utf-8") as f:
        test = list(csv.DictReader(f))

    # Calculate global majority predictions
    global_syllable_counts = Counter(r["syllable"] for r in train)
    global_tone_counts = Counter(r["tone"] for r in train)

    global_syllable, global_syllable_count = global_syllable_counts.most_common(1)[0]
    global_tone, global_tone_count = global_tone_counts.most_common(1)[0]

    global_syllable_prob = global_syllable_count / len(train)
    global_tone_prob = global_tone_count / len(train)

    # Group training characters by their phonetic component
    families = defaultdict(list)

    for row in train:
        families[row["phonetic"]].append(row)

    # Learn the most common syllable and tone for each family
    syllable_predictions = {}
    tone_predictions = {}
    syllable_probs = {}
    tone_probs = {}

    for phonetic, members in families.items():

        syllable_counts = Counter(r["syllable"] for r in members)
        tone_counts = Counter(r["tone"] for r in members)

        predicted_syllable, syllable_count = syllable_counts.most_common(1)[0]
        predicted_tone, tone_count = tone_counts.most_common(1)[0]

        syllable_predictions[phonetic] = predicted_syllable
        tone_predictions[phonetic] = predicted_tone

        syllable_probs[phonetic] = syllable_count / len(members)
        tone_probs[phonetic] = tone_count / len(members)

    # Evaluate on test data
    results = []

    syllable_correct = 0
    tone_correct = 0
    exact_correct = 0
    fallback_count = 0

    for row in test:

        phonetic = row["phonetic"]

        # Use global majority predictions for unseen phonetic families
        if phonetic not in syllable_predictions:

            pred_syllable = global_syllable
            pred_tone = global_tone

            syllable_prob = global_syllable_prob
            tone_prob = global_tone_prob

            fallback_count += 1

        else:

            pred_syllable = syllable_predictions[phonetic]
            pred_tone = tone_predictions[phonetic]

            syllable_prob = syllable_probs[phonetic]
            tone_prob = tone_probs[phonetic]

        actual_syllable = row["syllable"]
        actual_tone = row["tone"]

        # Update accuracy counts
        syllable_correct += pred_syllable == actual_syllable
        tone_correct += pred_tone == actual_tone

        exact_correct += (
            pred_syllable == actual_syllable
            and pred_tone == actual_tone
        )

        # Store individual predictions
        results.append({
            "Character": row["character"],
            "Predicted Tone": pred_tone,
            "True Tone": actual_tone,
            "Prob of Tone Prediction": tone_prob,
            "Predicted Pinyin": pred_syllable,
            "True Pinyin": actual_syllable,
            "Prob of Pinyin Prediction": syllable_prob
        })

    # Calculate metrics
    n = len(test)

    tone_accuracy = tone_correct / n if n > 0 else 0
    pron_accuracy = syllable_correct / n if n > 0 else 0
    exact_accuracy = exact_correct / n if n > 0 else 0

    # Save predictions to CSV
    results_df = pd.DataFrame(results)
    results_df.to_csv("data/baseline_results.csv", index=False)

    # Display results
    print("Tone accuracy:", round(tone_accuracy * 100, 2), "%")
    print("Pronunciation accuracy:", round(pron_accuracy * 100, 2), "%")
    print("Exact Pinyin accuracy:", round(exact_accuracy * 100, 2), "%")


if __name__ == "__main__":
    main()
