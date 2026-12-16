from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
arrays = pd.read_csv(folder / "arrays.csv")

a = arrays["a"].to_numpy()
b = arrays[["b"]].to_numpy()
print("a:", a, a.shape)
print("b:", b.ravel(), b.shape)

# Проверка перед поэлементным вычитанием
try:
    assert a.shape == b.shape, "Формы массивов различаются"
except AssertionError as error:
    print("AssertionError:", error)
# %%
# Отдельно показываем результат трансляции
matrix = a - b
print(matrix)
print("Индексы нулей (строка, столбец):", np.argwhere(matrix == 0).tolist())
count = 0
for value in np.intersect1d(a, b):
    count += np.count_nonzero(a == value) * np.count_nonzero(b == value)
print("По кратностям:", count, "В матрице:", np.count_nonzero(matrix == 0))
