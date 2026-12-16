from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
data = pd.read_csv(folder / "data.csv")

for col in data:
    print(col, sorted(data[col]))
    print(f"Среднее = {data[col].mean():.4f}, медиана = {data[col].median():g}")
print("Замен:", (data.before != data.after).sum())
print(f"Изменение среднего: {abs(data.after.mean() - data.before.mean()):.4f}")
print("Изменение медианы:", abs(data.after.median() - data.before.median()))
