import pandas as pd
df = pd.read_csv("data.csv")
df = df.rename(columns={"old": "new"})
df.columns = [c.lower() for c in df.columns]
print(df.columns.tolist())
