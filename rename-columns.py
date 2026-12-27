import pandas as pd
df = pd.read_csv("data.csv")
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
print(df.columns.tolist())
