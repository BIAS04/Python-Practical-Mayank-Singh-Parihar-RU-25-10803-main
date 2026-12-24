# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": [f"Student_{i:02d}" for i in range(1, 21)],
    "Python": [78, 85, 92, 67, 73, 88, 91, 56, 64, 80, 75, 83, 69, 95, 72, 86, 61, 79, 90, 68],
    "Java":   [82, 79, 94, 70, 68, 90, 87, 59, 72, 84, 77, 81, 65, 92, 74, 88, 63, 76, 89, 71],
    "DBMS":   [75, 88, 90, 62, 79, 85, 93, 54, 67, 82, 73, 86, 71, 96, 69, 84, 60, 80, 92, 66],
    "Maths":  [80, 84, 89, 65, 71, 92, 86, 58, 69, 78, 74, 88, 63, 94, 76, 83, 62, 81, 91, 70],
    "English":[77, 81, 95, 72, 75, 87, 90, 61, 70, 85, 79, 82, 68, 93, 73, 89, 64, 78, 88, 74]
}

df = pd.DataFrame(data)
subjects = ["Python", "Java", "DBMS", "Maths", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(assign_grade)

print("===== STUDENT PERFORMANCE =====")
print(df)
print("\nSubject averages:")
averages = df[subjects].mean()
print(averages)
print("\nGrade distribution:")
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
print(grade_counts)

# Chart 1: grouped/colored bar chart of subject averages with value labels.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.set_title("Average Marks by Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f"{bar.get_height():.1f}", ha="center")
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# Chart 2: grade distribution pie chart with the largest slice exploded.
fig, ax = plt.subplots(figsize=(7, 7))
largest_index = grade_counts.values.argmax()
explode = [0.1 if i == largest_index else 0 for i in range(len(grade_counts))]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode)
ax.set_title("Student Grade Distribution")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# Chart 3: histogram of overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("overall_percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved: subject_average_bar.png, grade_distribution_pie.png,")
print("overall_percentage_histogram.png and student_performance.csv")
