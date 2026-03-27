import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

data = {
    "age": [25, 30, np.nan, 35, 40, 30],
    "salary": [50000, 60000, 55000, np.nan, 80000, 60000],
    "city": [
        "hyderabad",
        "HYDERABAD",
        "Hyderabad",
        "Bangalore",
        "bangalore",
        "HYDERABAD",
    ],
    "experience": [2, 5, 3, 8, 10, 5],
}

df = pd.DataFrame(data)
print("--- Original Messy Data ---")
print(df)

df = df.drop_duplicates().reset_index(drop=True)

df["age"] = df["age"].fillna(df["age"].mean())
df["salary"] = df["salary"].fillna(df["salary"].median())

df["city"] = df["city"].str.title()

scaler = MinMaxScaler()
df[["age", "salary"]] = scaler.fit_transform(df[["age", "salary"]])

print("\n--- Final Cleaned & Scaled Data ---")
print(df)
