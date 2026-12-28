import pandas as pd
df = pd.read_csv("data.csv")
df["country"] = df["country"].replace({"US": "United States", "UK": "United Kingdom"})
