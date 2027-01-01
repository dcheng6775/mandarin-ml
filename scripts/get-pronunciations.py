# generates pronunciations.csv in data, listing all possible (unique) components 

import pandas as pd

df = pd.read_csv("data/characters.csv")

components = set(df["syllable"])

rows = []
for component in components:
    if pd.notna(component):
        rows.append({"syllable": component})

pd.DataFrame(rows).to_csv("data/pronunciations.csv", index=False)