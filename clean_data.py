import pandas as pd

df = pd.read_csv("messy.csv")
df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()
df = df.drop_duplicates()
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["phone_ok"] = df["phone"].astype(str).str.fullmatch(r"01\d{9}")

print(df)
df.to_csv("clean.csv", index=False)
