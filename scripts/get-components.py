# generates components.csv in data, listing all possible (unique) components 

import pandas as pd

df = pd.read_csv("data/characters.csv")

components = set(df["phonetic"]).union(df["radical"])

rows = []
for component in components:
    if pd.notna(component):
        rows.append({"component": component})

pd.DataFrame(rows).to_csv("data/components.csv", index=False)