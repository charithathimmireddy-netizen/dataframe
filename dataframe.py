import pandas as pd
df = pd.DataFrame({
    "City": ["Pune", "Mumbai", "Pune", "Delhi", "Mumbai", "Mumbai"],
    "Sales": [200, 450, 180, 300, 500, 420]
})

print(df["Sales"].describe())
print(df["City"].value_counts())