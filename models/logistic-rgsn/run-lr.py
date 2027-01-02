# Runs logistic regression

from sklearn.linear_model import LogisticRegression
import numpy as np
import pandas as pd
import warnings

warnings.filterwarnings("ignore", message="Setting penalty=None will ignore the C and l1_ratio parameters")

def fit_model(X_train, Y, X_test):
    num_outputs = Y.shape[1]
    probs = np.zeros((X_test.shape[0], num_outputs))

    for k in range(num_outputs):
        Y_k = Y[:, k]
        if len(np.unique(Y_k)) < 2:
            probs[:, k] = Y_k[0]
            continue
        model = LogisticRegression(C=np.inf, solver="lbfgs", max_iter=2000)
        model.fit(X_train, Y_k)
        probs[:, k] = model.predict_proba(X_test)[:, 1]
    return probs

def main(): 
    print("Note for the following inputs, you must name the exact file path relative to the root folder!")
    comp_train = np.load(input("Input file name of your training matrix (components): "))
    comp_test = np.load(input("Input file name of your test matrix (components): "))
    tone_train = np.load(input("Input file name of your observations of training (tones): "))
    pron_train = np.load(input("Input file name of your observations of training (pinyin pronunciation): "))

    probs_tones = fit_model(comp_train, tone_train, comp_test)
    probs_prons = fit_model(comp_train, pron_train, comp_test)

    predicted_tones = np.argmax(probs_tones, axis=1) + 1
    predicted_prons_index = np.argmax(probs_prons, axis=1)

    test_data = pd.read_csv("data/testCharactersRand.csv")

    pronunciations = pd.read_csv("data/pronunciations.csv")
    predicted_prons = pronunciations["syllable"].iloc[predicted_prons_index].to_numpy()

    actual_tones = test_data["tone"].to_numpy()
    actual_prons = test_data["syllable"].to_numpy()

    tone_accuracy = np.mean(predicted_tones == actual_tones)
    pron_accuracy = np.mean(predicted_prons == actual_prons)
    exact_accuracy = np.mean((predicted_prons == actual_prons) & (predicted_tones == actual_tones))

    print("Tone accuracy:", round(tone_accuracy * 100, 2), "%")
    print("Pronunciation accuracy:", round(pron_accuracy * 100, 2), "%")
    print("Exact Pinyin accuracy:", round(exact_accuracy * 100, 2), "%")



    predicted_tone_probs = np.max(probs_tones, axis=1)
    predicted_pron_probs = np.max(probs_prons, axis=1)

    results = pd.DataFrame({
        "Character": test_data["character"],
        "Predicted Tone": predicted_tones,
        "True Tone": actual_tones,
        "Prob of Tone Prediction": predicted_tone_probs,
        "Predicted Pinyin": predicted_prons,
        "True Pinyin": actual_prons,
        "Prob of Pinyin Prediction": predicted_pron_probs
    })

    results.to_csv("data/logistic_regression_results.csv", index=False)

if __name__ == "__main__":
    main()