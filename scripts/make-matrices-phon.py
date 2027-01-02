
# Makes compMatrixTrainPhon.npy and compMatrixTestPhon.npy
# These matrices contain ONLY phonetic components.

import numpy as np
import pandas as pd

filename = input("Enter training CSV filename (in data folder): ")
testfilename = input("Enter testing CSV filename (in data folder): ")

comps = pd.read_csv("data/components.csv")
chars = pd.read_csv("data/" + filename)
charsTest = pd.read_csv("data/" + testfilename)

compIndex = pd.Index(comps["component"])

# Training matrix
compMatrixTrainPhon = np.zeros((len(chars), len(comps)), dtype=int)

for i in range(len(chars)):
    phonetic = chars.loc[i, "phonetic"]
    position = compIndex.get_indexer([phonetic])[0]

    if position != -1:
        compMatrixTrainPhon[i, position] = 1

np.save("data/compMatrixTrainPhon.npy", compMatrixTrainPhon)

# Testing matrix
compMatrixTestPhon = np.zeros((len(charsTest), len(comps)), dtype=int)

for i in range(len(charsTest)):
    phonetic = charsTest.loc[i, "phonetic"]
    position = compIndex.get_indexer([phonetic])[0]

    if position != -1:
        compMatrixTestPhon[i, position] = 1

np.save("data/compMatrixTestPhon.npy", compMatrixTestPhon)

print("Phonetic component matrices saved successfully.")
