
# Makes compMatrixTrainRad.npy and compMatrixTestRad.npy
# These matrices contain ONLY radical components.

import numpy as np
import pandas as pd

filename = input("Enter training CSV filename (in data folder): ")
testfilename = input("Enter testing CSV filename (in data folder): ")

comps = pd.read_csv("data/components.csv")
chars = pd.read_csv("data/" + filename)
charsTest = pd.read_csv("data/" + testfilename)

compIndex = pd.Index(comps["component"])

# Training matrix
compMatrixTrainRad = np.zeros((len(chars), len(comps)), dtype=int)

for i in range(len(chars)):
    radical = chars.loc[i, "radical"]
    position = compIndex.get_indexer([radical])[0]

    if position != -1:
        compMatrixTrainRad[i, position] = 1

np.save("data/compMatrixTrainRad.npy", compMatrixTrainRad)

# Testing matrix
compMatrixTestRad = np.zeros((len(charsTest), len(comps)), dtype=int)

for i in range(len(charsTest)):
    radical = charsTest.loc[i, "radical"]
    position = compIndex.get_indexer([radical])[0]

    if position != -1:
        compMatrixTestRad[i, position] = 1

np.save("data/compMatrixTestRad.npy", compMatrixTestRad)

print("Radical component matrices saved successfully.")
