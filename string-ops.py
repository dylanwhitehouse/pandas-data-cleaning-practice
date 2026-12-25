import pandas as pd
df = pd.read_csv("data.csv")
df["name"] = df["name"].str.strip().str.title()
df["email"] = df["email"].str.lower()
