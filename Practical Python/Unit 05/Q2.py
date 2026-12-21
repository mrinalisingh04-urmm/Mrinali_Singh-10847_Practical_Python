
# Q5.2 MULTI-CHART STUDENT PERFORMANCE REPORT

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# STEP 1: CREATE STUDENT DATAFRAME

data = {
    "Student": [
        "Aman", "Rahul", "Priya", "Neha", "Rohan",
        "Sneha", "Karan", "Anjali", "Vikas", "Meera",
        "Arjun", "Pooja", "Nitin", "Kavya", "Raj",
        "Simran", "Mohit", "Isha", "Varun", "Riya",
        "Sahil", "Tanya", "Deepak", "Aditi", "Manish"
    ],

    "Python": [
        85, 78, 92, 65, 88, 90, 45, 95, 72, 81,
        76, 89, 55, 93, 68, 84, 73, 96, 60, 87,
        79, 91, 66, 82, 74
    ],

    "Java": [
        80, 75, 88, 70, 85, 92, 50, 90, 78, 83,
        69, 86, 58, 94, 72, 81, 77, 89, 65, 91,
        74, 95, 62, 84, 79
    ],

    "Maths": [
        90, 82, 95, 68, 78, 85, 42, 98, 75, 88,
        72, 91, 60, 96, 70, 87, 79, 93, 64, 89,
        81, 94, 67, 86, 76
    ],

    "DSA": [
        75, 80, 90, 60, 85, 88, 40, 92, 70, 82,
        78, 87, 55, 95, 65, 83, 74, 91, 62, 86,
        79, 93, 68, 84, 77
    ],

    "AI_ML": [
        88, 76, 94, 72, 90, 85, 48, 96, 79, 84,
        73, 92, 57, 97, 69, 86, 78, 95, 66, 89,
        82, 91, 71, 87, 75
    ]
}

df = pd.DataFrame(data)

print("===== STUDENT DATAFRAME =====")
print(df)


# STEP 2: CALCULATE SUBJECT AVERAGES

subjects = ["Python", "Java", "Maths", "DSA", "AI_ML"]

subject_averages = df[subjects].mean()

print("\n===== SUBJECT AVERAGES =====")
print(subject_averages)


# STEP 3: CALCULATE TOTAL AND PERCENTAGE

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / len(subjects)


# STEP 4: ASSIGN GRADES

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 80:
        return "B"

    elif percentage >= 70:
        return "C"

    elif percentage >= 60:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)


print("\n===== STUDENT PERFORMANCE REPORT =====")
print(df)


# STEP 5: GRADE DISTRIBUTION

grade_counts = df["Grade"].value_counts()

print("\n===== GRADE DISTRIBUTION =====")
print(grade_counts)


# STEP 6: BAR CHART

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subjects,
    subject_averages,
    label="Average Marks"
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 100)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.legend()

# Value labels
for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "subject_bar_chart.png",
    dpi=300
)

plt.show()


# STEP 7: PIE CHART

plt.figure(figsize=(8, 8))

explode = [
    0.1 if grade == grade_counts.idxmax() else 0
    for grade in grade_counts.index
]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.tight_layout()

plt.savefig(
    "grade_pie_chart.png",
    dpi=300
)

plt.show()


# STEP 8: HISTOGRAM

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.legend()

plt.tight_layout()

plt.savefig(
    "percentage_histogram.png",
    dpi=300
)

plt.show()


# STEP 9: SAVE STUDENT REPORT

df.to_csv("student_performance_report.csv", index=False)

print("\n===== CHARTS GENERATED SUCCESSFULLY =====")

print("1. subject_bar_chart.png")
print("2. grade_pie_chart.png")
print("3. percentage_histogram.png")

print("\nStudent report saved successfully!")
