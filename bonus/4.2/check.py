from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent

m = pd.read_csv(folder / "flights.csv").to_numpy()
print("m[:, 1]  ", m[:, 1].shape)
print("m[:, 1:2]", m[:, 1:2].shape)
print("Значения совпадают:", np.array_equal(m[:, 1], m[:, 1:2].ravel()))
# %%
a = m.copy()
a[:, 1] = np.arange(30)
print("1. Запись (30,) в (30,) прошла")

b = m.copy()
try:
    b[:, 1:2] = np.arange(30)
except ValueError as error:
    print("2. ValueError:", error)
else:
    raise RuntimeError("Ожидалась несовместимость форм")

c = m.copy()
c[:, 1:2] = np.arange(30)[:, None]
print("3. Запись (30, 1) в (30, 1) прошла")
print("Столбцы после 1 и 3 совпадают:", np.array_equal(a[:, 1], c[:, 1]))
