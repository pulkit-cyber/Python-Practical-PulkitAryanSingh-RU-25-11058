# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 5
# Question    : 5.2 - Multi-Chart Student Performance Report

import os

import matplotlib
matplotlib.use("Agg")               # save charts to files without opening windows
import matplotlib.pyplot as plt
import pandas as pd

FOLDER = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Python"]
COLORS = ["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3"]

# name, then marks in the 5 subjects
DATA = [
    ("Aarav", 92, 88, 85, 90, 95), ("Aditi", 78, 74, 80, 85, 82),
    ("Akash", 65, 58, 62, 70, 68), ("Ananya", 88, 91, 86, 84, 93),
    ("Arjun", 45, 52, 48, 60, 55), ("Bhavya", 72, 69, 75, 78, 80),
    ("Chirag", 35, 30, 42, 45, 38), ("Deepika", 81, 77, 79, 88, 84),
    ("Dev", 55, 61, 57, 66, 72), ("Esha", 95, 93, 90, 89, 97),
    ("Farhan", 68, 72, 65, 74, 76), ("Gauri", 76, 70, 73, 82, 79),
    ("Harsh", 48, 44, 50, 58, 52), ("Isha", 84, 80, 82, 90, 86),
    ("Jatin", 28, 35, 32, 48, 40), ("Kavya", 90, 85, 88, 92, 91),
    ("Lakshya", 62, 66, 59, 63, 70), ("Manya", 73, 79, 71, 76, 85),
    ("Nikhil", 57, 49, 54, 62, 60), ("Ojas", 82, 86, 78, 72, 88),
    ("Priya", 69, 75, 72, 81, 77), ("Rahul", 41, 46, 39, 55, 50),
    ("Sneha", 87, 83, 89, 91, 90), ("Tanvi", 60, 64, 68, 73, 66),
]

df = pd.DataFrame(DATA, columns=["Name"] + SUBJECTS)
df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / len(SUBJECTS)
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 55, 70, 85, 101],
                     labels=["F", "D", "C", "B", "A"], right=False)

subject_averages = df[SUBJECTS].mean()

print(df.to_string(index=False))
print("\nSubject averages:")
print(subject_averages.round(2).to_string())
print("\nStudents per grade:")
print(df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).to_string())


def save_chart(figure, filename):
    figure.savefig(os.path.join(FOLDER, filename), dpi=300, bbox_inches="tight")
    plt.close(figure)
    print("Saved", filename)


# ---------- (a) Bar chart: average marks per subject ----------
fig, ax = plt.subplots(figsize=(9, 5.5))
bars = ax.bar(SUBJECTS, subject_averages, color=COLORS)
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)
ax.set_axisbelow(True)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend(bars, SUBJECTS, title="Subject", loc="center left", bbox_to_anchor=(1.01, 0.5))
save_chart(fig, "bar_subject_averages.png")

# ---------- (b) Pie chart: grade distribution ----------
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"])
grade_counts = grade_counts[grade_counts > 0]
largest = grade_counts.idxmax()                     # the top (biggest) slice
explode = [0.1 if grade == largest else 0 for grade in grade_counts.index]

fig, ax = plt.subplots(figsize=(7, 6))
wedges, _, _ = ax.pie(grade_counts, labels=[f"Grade {g}" for g in grade_counts.index],
                      autopct="%1.1f%%", explode=explode, startangle=90, colors=COLORS)
ax.set_title("Grade Distribution")
ax.legend(wedges, [f"{g}: {n} students" for g, n in grade_counts.items()],
          title="Grades", loc="center left", bbox_to_anchor=(1.05, 0.5))
save_chart(fig, "pie_grade_distribution.png")

# ---------- (c) Histogram: overall percentages ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=range(30, 101, 10), color="#4c72b0",
        edgecolor="black", label="Students")
mean_percentage = df["Percentage"].mean()
ax.axvline(mean_percentage, color="red", linestyle="--",
           label=f"Class mean = {mean_percentage:.1f}%")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.set_axisbelow(True)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
save_chart(fig, "histogram_percentages.png")
