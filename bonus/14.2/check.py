from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
vectors = pd.read_csv(folder / "vectors.csv")

print(vectors.to_string(index=False))
query, short_doc, long_doc = vectors.iloc[:, 1:].to_numpy()
# %%
for name, doc in [("short", short_doc), ("long", long_doc)]:
    dot = np.dot(query, doc)
    cosine = dot / (np.linalg.norm(query) * np.linalg.norm(doc))
    normalized = np.dot(query / np.linalg.norm(query), doc / np.linalg.norm(doc))
    print(f"{name}: dot = {dot}, косинус = {cosine:.4f}, dot после L2 = {normalized:.4f}")
