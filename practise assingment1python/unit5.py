# Unit 5: Data Manipulation & Visualization using Pandas & Matplotlib
# Question 5.1 :- Create a Pandas DataFrame of at least 15 sales
# transactions ( Order_ID, Date, Region, Category,
# Product, Units_Sold, Unit_Price ) containing
# intentional missing values ( NaN ) and 2 duplicate rows.
# Remove duplicates, impute missing values using column
# median/mode, compute Total_Sales via Series arithmetic
# & data alignment, filter using loc / iloc , and produce
# grouped summaries ( groupby + agg : sum, mean, count)
# by Region and Category along with describe()

# code
import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1, 16),
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Mouse", "Shoes", "Oil", "Tablet",
                "Jacket", "Sugar", "Keyboard", "Tshirt", "Milk"],
    "Units_Sold": [2, 5, np.nan, 3, 4, 6, 2, 5, 3, 2,
                   4, 5, 3, np.nan, 6],
    "Unit_Price": [40000, 500, 100, 20000, 800, 60,
                   500, 1500, 120, 15000, 2000, 50,
                   700, 600, 70]
}

df = pd.DataFrame(data)

# Add duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

# Calculate total sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Filtering using loc
print("\nUsing loc:")
print(df.loc[df["Total_Sales"] > 1000])

# Filtering using iloc
print("\nUsing iloc:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical Summary
print("\nDescription:")
print(df.describe())


# Question 5.2 :- Using a Pandas DataFrame of 20+ students across 5
# subjects, compute subject averages, total scores, and grade
# categories ( A/B/C/D/F ). Generate and save three styled
# Matplotlib charts: (a) a grouped/colored Bar Chart
# comparing average marks per subject with value labels, (b) a
# Pie Chart displaying percentage grade distribution with
# exploded top slice, and (c) a Histogram showing the
# distribution of overall percentages. Include legends, grids,
# titles, and save each as a high-DPI .png

# code
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["A", "B", "C", "D", "E", "F", "G", "H",
             "I", "J", "K", "L", "M", "N", "O",
             "P", "Q", "R", "S", "T"],
    "Python": [90, 80, 70, 60, 85, 75, 95, 55, 65, 88,
               72, 82, 91, 68, 77, 84, 59, 93, 71, 86],
    "Maths": [85, 75, 65, 55, 80, 70, 90, 50, 60, 82,
              68, 78, 88, 64, 73, 81, 54, 89, 67, 83],
    "DSA": [88, 78, 68, 58, 83, 73, 92, 53, 63, 85,
            70, 80, 90, 66, 75, 82, 56, 91, 69, 84],
    "English": [80, 85, 75, 65, 90, 80, 95, 60, 70, 88,
                78, 82, 92, 72, 77, 86, 62, 94, 74, 89],
    "AI_ML": [92, 82, 72, 62, 87, 77, 96, 57, 67, 90,
              74, 84, 93, 70, 79, 86, 61, 95, 73, 88]
}

df = pd.DataFrame(data)

subjects = ["Python", "Maths", "DSA", "English", "AI_ML"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)

# Subject Average
avg = df[subjects].mean()
print("\nSubject Averages:\n", avg)

# Chart 1: Bar Chart
avg.plot(kind="bar", title="Subject Average Marks")
plt.ylabel("Average Marks")
plt.xlabel("Subjects")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
grades = df["Grade"].value_counts()

plt.pie(grades, labels=grades.index, autopct="%1.1f%%",
        explode=[0.1] + [0] * (len(grades)-1))
plt.title("Grade Distribution")
plt.legend()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.hist(df["Percentage"], bins=5, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("All Charts Saved Successfully")
