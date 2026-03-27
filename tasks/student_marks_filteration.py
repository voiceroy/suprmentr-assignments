import pandas as pd
import numpy as np

data = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
    "maths": [85, 70, 95, np.nan, 88, 60],
    "science": [90, 80, 85, 75, 92, 65],
    "english": [78, 82, 88, 80, 95, 70],
    "dept": ["CS", "EC", "CS", "EC", "CS", "EC"],
}
df_dummy = pd.DataFrame(data)
df_dummy.to_csv("students.csv", index=False)

df = pd.read_csv("students.csv")

df["maths"] = df["maths"].fillna(df["maths"].mean())

subjects = ["maths", "science", "english"]
df["total"] = df[subjects].sum(axis=1)
df["average"] = df[subjects].mean(axis=1)

top_3 = df.sort_values(by="total", ascending=False).head(3)

dept_avg = df.groupby("dept")[subjects].mean()

high_achievers = df[(df["maths"] > 75) & (df["science"] > 75) & (df["english"] > 75)]

print("--- Processed Data ---")
print(df)
print("\n--- Top 3 Students ---")
print(top_3[["name", "total"]])
print("\n--- Department Wise Average ---")
print(dept_avg)
print("\n--- Students with >75 in all subjects ---")
print(high_achievers["name"].tolist())
