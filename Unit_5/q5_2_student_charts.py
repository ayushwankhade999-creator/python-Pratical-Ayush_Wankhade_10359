# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(np.random.randint(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i+1:02d}" for i in range(n)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.head(), "\n\nSubject averages:\n", averages, "\n\nGrade distribution:\n", grade_counts)
df.to_csv("student_data.csv", index=False)

# (a) Bar chart
colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart with exploded top slice
explode = [0.12 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
wedges, *_ = ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
                    shadow=True, startangle=90, colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(grade_counts)])
ax.legend(wedges, grade_counts.index, title="Grade", loc="best")
ax.set_title("Grade Distribution")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
