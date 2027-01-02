# Makes the matrices compMatrix, toneMatrix, pronMatrix
# saved as compMatrix.npy, toneMatrix.npy, pronMatrix.npy in data folder

# First you have to input the set of data you want to use as training set. 
# To do so, list its name (including .csv extension) WITHOUT naming the the folder it is in.
# (The data must be in the data folder)
# example: to use the data/characters.csv file, you input 'characters.csv'

# compMatrix
#   Each column represents a component. 
#   Each row represents a character
#   A(ij) = 1 if character i has component j as a phonetic or radical in characters.csv
#   A(ij) = 0 otherwise. 

# There is compMatrixTest and compMatrixTrain, one for the test data set and one for the train data set. 

# toneMatrix
#   Each column represents a tone (1, 2, 3, 4, 5)
#   Each row represents a character
#   A(ij) = 1 if character i is pronounced with tone j
#   A(ij) = 0 o.w.

# pronMatrix
#   Each column represents a possible pronounciation (one of them in pronunciations.csv)
#   Each row represents a character
#   A(ij) = 1 if character i is pronunced with pronunciation j
#   A(ij) = 0 o.w.



import numpy as np
import pandas as pd

filename = input("List the name of the file that is in the data folder you want to use as training set:")
testfilename = input("List the name of the file that is in the data folder you want to use as testing set:")



comps = pd.read_csv("data/components.csv")
chars = pd.read_csv("data/" + filename)
prons = pd.read_csv("data/pronunciations.csv")
charsTest = pd.read_csv("data/" + testfilename)

compMatrixTrain = np.zeros((len(comps), len(chars)), dtype=int)

compIndex = pd.Index(comps["component"])

for j in range(len(chars)):
    radical = chars.loc[j, "radical"]
    phonetic = chars.loc[j, "phonetic"]
    radicalPosition = compIndex.get_indexer([radical])[0]
    phoneticPosition = compIndex.get_indexer([phonetic])[0]
    if radicalPosition != -1:
        compMatrixTrain[radicalPosition, j] = 1
    if phoneticPosition != -1:
        compMatrixTrain[phoneticPosition, j] = 1

np.save("data/compMatrixTrain.npy", compMatrixTrain.T)

compMatrixTest = np.zeros((len(comps), len(charsTest)), dtype=int)

compIndexTest = pd.Index(comps["component"])

for j in range(len(charsTest)):
    radical = charsTest.loc[j, "radical"]
    phonetic = charsTest.loc[j, "phonetic"]
    radicalPosition = compIndexTest.get_indexer([radical])[0]
    phoneticPosition = compIndexTest.get_indexer([phonetic])[0]
    if radicalPosition != -1:
        compMatrixTest[radicalPosition, j] = 1
    if phoneticPosition != -1:
        compMatrixTest[phoneticPosition, j] = 1

np.save("data/compMatrixTest.npy", compMatrixTest.T)


toneMatrix = np.zeros((len(chars), 5), dtype=int)

for i in range(len(chars)):
    tone = chars.loc[i, "tone"]
    tone = int(chars.loc[i, "tone"])
    toneMatrix[i, tone - 1] = 1

np.save("data/toneMatrix.npy", toneMatrix)


pronMatrix = np.zeros((len(chars), len(prons)), dtype=int)

pronIndex = pd.Index(prons["syllable"])

for i in range(len(chars)):
    pron = chars.loc[i, "syllable"]
    pronPosition = pronIndex.get_indexer([pron])[0]
    if pronPosition != -1:
        pronMatrix[i, pronPosition] = 1

np.save("data/pronMatrix.npy", pronMatrix)