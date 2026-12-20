import pandas as pd
df = pd.read_csv("data.csv")
df = df.dropna().drop_duplicates()
print(df.info())
