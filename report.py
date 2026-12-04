import pandas as pd

df = pd.read_excel("books.xlsx")
print(df["price_gbp"].mean())
print(df.nlargest(10, "price_gbp")[["title", "price_gbp"]])
print(df["rating"].value_counts())

with pd.ExcelWriter("report.xlsx") as w:
    df.to_excel(w, sheet_name="data", index=False)
    df["rating"].value_counts().to_frame("count").to_excel(w, sheet_name="ratings")
    df.nlargest(10, "price_gbp").to_excel(w, sheet_name="top10", index=False)
