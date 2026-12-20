# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(11)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(np.random.randint(35, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    return "A" if p >= 85 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv("student_data.csv", index=False)

averages = df[subjects].mean()
print("Subject averages:\n", averages.round(2))
print("\nGrade counts:\n", df["Grade"].value_counts())
print(df.head())

# (a) Bar chart
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black", label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart_subject_averages.png", dpi=300)
plt.close(fig)

counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode,
                                  startangle=90, shadow=True,
                                  colors=["#2ca02c", "#1f77b4", "#ff7f0e", "#9467bd", "#d62728"][:len(counts)])
ax.legend(wedges, [f"Grade {g} ({c})" for g, c in counts.items()], title="Grades", loc="lower right")
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig("pie_chart_grade_distribution.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", alpha=0.85, label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("histogram_percentages.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart_subject_averages.png, pie_chart_grade_distribution.png, histogram_percentages.png")