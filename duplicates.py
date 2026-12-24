import pandas as pd
df = pd.read_csv("data.csv")
print("Before:", len(df))
df = df.drop_duplicates(subset=["email"])
print("After:", len(df))
