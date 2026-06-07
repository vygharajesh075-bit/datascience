import pandas as pd
import numpy as np

# -----------------------------
# 1. CREATE DATA
# -----------------------------
data = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "age": [25, 30, 35, 40, 29],
    "salary": [50000, 60000, 70000, 80000, 65000],
    "city": ["NY", "LA", "NY", "LA", "NY"]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# -----------------------------
# 2. BASIC INFO
# -----------------------------
print("\nInfo:")
print(df.info())

print("\nDescribe:")
print(df.describe())

print("\nColumns:", df.columns)
print("Shape:", df.shape)

# -----------------------------
# 3. SELECTING DATA
# -----------------------------
print("\nSelect column:")
print(df["name"])

print("\nSelect multiple columns:")
print(df[["name", "salary"]])

print("\nSelect row (iloc):")
print(df.iloc[0])

print("\nSelect row (loc):")
print(df.loc[0])

# -----------------------------
# 4. FILTERING
# -----------------------------
print("\nAge > 30:")
print(df[df["age"] > 30])

print("\nCity == NY:")
print(df[df["city"] == "NY"])

# -----------------------------
# 5. ADD / MODIFY COLUMN
# -----------------------------
df["bonus"] = df["salary"] * 0.1
print("\nAdded bonus column:\n", df)

df["age"] = df["age"] + 1
print("\nUpdated age:\n", df)

# -----------------------------
# 6. HANDLE MISSING DATA
# -----------------------------
df.loc[2, "salary"] = np.nan

print("\nWith missing value:\n", df)

print("\nFill missing:")
df["salary"] = df["salary"].fillna(df["salary"].mean())
print(df)

# -----------------------------
# 7. GROUPBY (VERY IMPORTANT)
# -----------------------------
print("\nGroup by city (avg salary):")
print(df.groupby("city")["salary"].mean())

print("\nGroup multiple:")
print(df.groupby("city").agg({
    "salary": "mean",
    "age": "max"
}))

# -----------------------------
# 8. SORTING
# -----------------------------
print("\nSort by salary:")
print(df.sort_values(by="salary", ascending=False))

# -----------------------------
# 9. VALUE COUNTS
# -----------------------------
print("\nCity counts:")
print(df["city"].value_counts())

# -----------------------------
# 10. APPLY FUNCTION
# -----------------------------
def categorize(salary):
    return "High" if salary > 65000 else "Low"

df["category"] = df["salary"].apply(categorize)
print("\nCategory column:\n", df)

# -----------------------------
# 11. MERGE (JOIN)
# -----------------------------
df2 = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "department": ["HR", "IT", "Finance"]
})

merged = pd.merge(df, df2, on="name", how="left")
print("\nMerged Data:\n", merged)

# -----------------------------
# 12. DROP / RENAME
# -----------------------------
df = df.drop(columns=["bonus"])
df = df.rename(columns={"salary": "income"})
print("\nAfter drop & rename:\n", df)

# -----------------------------
# 13. EXPORT / IMPORT
# -----------------------------
df.to_csv("output.csv", index=False)

# To read:
# df = pd.read_csv("output.csv")

# -----------------------------
# 14. PIVOT TABLE
# -----------------------------
pivot = df.pivot_table(values="income", index="city", aggfunc="mean")
print("\nPivot table:\n", pivot)

# -----------------------------
# 15. UNIQUE / NUNIQUE
# -----------------------------
print("\nUnique cities:", df["city"].unique())
print("Number of unique cities:", df["city"].nunique())