# Makes a component matrix compMatrix with the data in characters.csv
# Each column represents a character. 
# Each row represents a component, one of them in components.csv
# A(ij) = 1 if character j has component i as a phonetic or radical in characters.csv
# A(ij) = 0 otherwise. 

# saves the matrix as compMatrix.npy in data. 

import numpy as np
import pandas as pd

comps = pd.read_csv("data/components.csv")
chars = pd.read_csv("data/characters.csv")

# Create a matrix filled with zeros
compMatrix = np.zeros((len(comps), len(chars)), dtype=int)

# Create a lookup table for component positions
compIndex = pd.Index(comps["component"])

# Go through each character
for j in range(len(chars)):

    # Get its radical and phonetic component
    radical = chars.loc[j, "radical"]
    phonetic = chars.loc[j, "phonetic"]

    # Find their positions in the component list
    radicalPosition = compIndex.get_indexer([radical])[0]
    phoneticPosition = compIndex.get_indexer([phonetic])[0]

    # Mark their positions with 1
    if radicalPosition != -1:
        compMatrix[radicalPosition, j] = 1

    if phoneticPosition != -1:
        compMatrix[phoneticPosition, j] = 1

# Save the matrix
np.save("data/compMatrix.npy", compMatrix)