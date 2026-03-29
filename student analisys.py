import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student details.csv")

# Show data
print(df)

# Calculate Average
df["Average"] = df[["Maths","Physics","Chemistry"]].mean(axis=1)

print(df)

# Bar Chart
plt.bar(df["Name"], df["Average"])
plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.show()

# Pie Chart
plt.pie(df["Average"], labels=df["Name"], autopct='%1.1f%%')
plt.title("Student Performance Distribution")
plt.show()