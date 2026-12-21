import pandas as pd
df = pd.read_csv("data.csv")
df["date"] = pd.to_datetime(df["date"])
df["price"] = df["price"].astype(float)
print(df.dtypes)
