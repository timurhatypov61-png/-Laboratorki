from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
orders = pd.read_csv(folder / "orders.csv")

# В каждом заказе один товар, скидка 10 %
orders["discount"] = orders.price * 0.10
orders["revenue"] = orders.price - orders.discount
orders["profit"] = orders.revenue - orders.cost
print(orders.to_string(index=False))
# %%
totals = orders.groupby("category")[["revenue", "profit"]].sum()
print(totals)
for column in totals:
    ranking = totals.sort_values(column, ascending=False).index
    print(column, "→".join(ranking))
