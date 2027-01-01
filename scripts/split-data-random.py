# Splits the data in characters.csv randomly for a 80/20 split for training/testing
# The 80% goes into trainCharactersRand.csv, the 20% goes into testCharactersRand.csv 

import pandas as pd

# Load the characters table
chars = pd.read_csv("data/characters.csv")

# Randomly select 80% for training
trainChars = chars.sample(frac=0.8, random_state=42)

# Get the remaining 20% for testing
testChars = chars.drop(trainChars.index)

# Save both tables
trainChars.to_csv("data/trainCharactersRand.csv", index=False)
testChars.to_csv("data/testCharactersRand.csv", index=False)