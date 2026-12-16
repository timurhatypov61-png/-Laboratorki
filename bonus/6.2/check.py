from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
orders = pd.read_csv(folder / "orders.csv")
suppliers = pd.read_csv(folder / "suppliers.csv")

print(orders.to_string(index=False))
print(suppliers.to_string(index=False))
# %%
result = orders.merge(suppliers, on="product")
print(result.to_string(index=False))
print("Строк:", len(orders), "→", len(result))
print("Выручка:", orders.revenue.sum(), "→", result.revenue.sum())
# %%
# Собираем всех поставщиков товара в одну строку
grouped = suppliers.groupby("product", as_index=False).agg({"supplier": ", ".join})
fixed = orders.merge(grouped, on="product", how="left")
print("После группировки:", len(fixed), "заказа, выручка", fixed.revenue.sum())
