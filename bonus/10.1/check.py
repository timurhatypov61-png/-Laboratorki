from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
pvalues = pd.read_csv(folder / "pvalues.csv")

alpha = 0.05
df = pvalues.sort_values("p").reset_index(drop=True)
m = len(df)
bonf = df.copy()
bonf["limit"] = alpha / m
bonf["reject"] = bonf.p <= bonf.limit
print("Бонферрони")
print(bonf.to_string(index=False))
# %%
holm = df.copy()
holm["limit"] = alpha / (m - np.arange(m))
# Останавливаемся при первом превышении порога
holm["reject"] = (holm.p <= holm.limit).cummin()
print("Холм")
print(holm.to_string(index=False))
print("Отклонено по Бонферрони и Холму:", bonf.reject.sum(), holm.reject.sum())
