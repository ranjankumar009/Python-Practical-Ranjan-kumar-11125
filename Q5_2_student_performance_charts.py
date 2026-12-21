# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import matplotlib
matplotlib.use("Agg")          # save to files without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame({
    "Student": [f"Student_{i:02d}" for i in range(1, n + 1)],
    **{s: np.random.randint(35, 100, n) for s in subjects},
})
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 85:
        return "A"
    if p >= 70:
        return "B"
    if p >= 55:
        return "C"
    if p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
subject_avg = df[subjects].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", subject_avg)
print("\nGrade distribution:\n", grade_counts)
df.to_csv("students_performance.csv", index=False)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = ax.bar(subject_avg.index, subject_avg.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts.values]
wedges, texts, autotexts = ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
                                  startangle=90, shadow=True,
                                  colors=["#55A868", "#4C72B0", "#CCB974", "#DD8452", "#C44E52"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades", loc="best")
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
