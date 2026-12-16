from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
points = pd.read_csv(folder / "points.csv")

print(points.to_string(index=False))
labels = points["point"].tolist()
x = points[["x", "y"]].to_numpy()
sd = x.std(axis=0, ddof=1)
print("Выборочные sd:", sd.round(4))
# %%
for title, coords in [("До", x), ("После", x / sd)]:
    distances = np.linalg.norm(coords[:, None] - coords[None, :], axis=2)
    print(title)
    print(pd.DataFrame(distances, index=labels, columns=labels).round(4))
    # Исключаем расстояние от A до самой себя
    nearest = 1 + np.argmin(distances[0, 1:])
    print("Ближайшая к A точка:", labels[nearest])
