import pandas as pd
df = pd.read_csv("data.csv")
q1, q3 = df["price"].quantile([0.25, 0.75])
iqr = q3 - q1
clean = df[(df["price"] >= q1 - 1.5*iqr) & (df["price"] <= q3 + 1.5*iqr)]
