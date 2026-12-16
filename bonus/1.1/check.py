from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
samples = pd.read_csv(folder / "samples.csv")

a, b = samples.A, samples.B
print(samples.T.to_string(header=False))
for name, x in samples.items():
    print(f"{name}: среднее {x.mean():.10f}, sd {x.std(ddof=1):.10f}, медиана {x.median():g}")
print("Разность медиан по модулю:", abs(a.median() - b.median()))

if len(samples) != 15 or samples.isna().any().any() or not all(pd.api.types.is_integer_dtype(t) for t in samples.dtypes):
    raise ValueError("Нужны две выборки по 15 целых чисел")
if round(a.mean(), 9) != round(b.mean(), 9):
    raise ValueError("Средние различаются")
if round(a.std(ddof=1), 9) != round(b.std(ddof=1), 9):
    raise ValueError("Стандартные отклонения различаются")
if abs(a.median() - b.median()) < 5:
    raise ValueError("Слишком близкие медианы")
