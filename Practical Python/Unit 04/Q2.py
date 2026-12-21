
# Q4.2 STRUCTURED DATA ETL PIPELINE

import csv
import json
import xml.etree.ElementTree as ET
import html

# STEP 1: CREATE CSV FILE

students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Priya", "AIML", 92, "Pass"],
    [3, "Aman", "CSE", 45, "Fail"],
    [4, "Neha", "AIML", 78, "Pass"],
    [5, "Rohan", "ECE", 65, "Pass"],
    [6, "Sneha", "CSE", 88, "Pass"],
    [7, "Karan", "ECE", 35, "Fail"],
    [8, "Anjali", "AIML", 95, "Pass"],
    [9, "Vikas", "CSE", 72, "Pass"],
    [10, "Meera", "ECE", 81, "Pass"]
]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file created successfully!")


# STEP 2: READ CSV FILE

records = []

with open("students.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        records.append({
            "ID": int(row["ID"]),
            "Name": row["Name"],
            "Branch": row["Branch"],
            "Score": int(row["Score"]),
            "Status": row["Status"]
        })

print("\nTotal Records:", len(records))


# STEP 3: CALCULATE SUMMARY STATISTICS

scores = [record["Score"] for record in records]

print("\n===== SUMMARY STATISTICS =====")

print("Total Count:", len(scores))
print("Mean Score:", sum(scores) / len(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))


# STEP 4: GROUP-WISE STATISTICS

groups = {}

for record in records:

    branch = record["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(record["Score"])


print("\n===== BRANCH-WISE STATISTICS =====")

for branch, marks in groups.items():

    print("\nBranch:", branch)
    print("Count:", len(marks))
    print("Mean:", round(sum(marks) / len(marks), 2))
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))


# STEP 5: FILTER RECORDS

threshold = 70

filtered_records = [
    record for record in records
    if record["Score"] >= threshold
]

print("\n===== FILTERED RECORDS =====")

for record in filtered_records:
    print(record)


# STEP 6: EXPORT TO JSON

with open("students.json", "w") as file:

    json.dump(
        filtered_records,
        file,
        indent=4
    )

print("\nJSON file created successfully!")


# STEP 7: EXPORT TO XML

root = ET.Element("Students")

for record in filtered_records:

    student = ET.SubElement(root, "Student")

    for key, value in record.items():

        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write(
    "students.xml",
    encoding="utf-8",
    xml_declaration=True
)

print("XML file created successfully!")


# STEP 8: EXPORT TO HTML

with open("students.html", "w") as file:

    file.write("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Report</title>
        <style>
            body {
                font-family: Arial;
                background-color: #f2f2f2;
                padding: 20px;
            }

            h2 {
                text-align: center;
                color: darkblue;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                background-color: white;
            }

            th, td {
                border: 1px solid black;
                padding: 10px;
                text-align: center;
            }

            th {
                background-color: lightblue;
            }

            tr:nth-child(even) {
                background-color: #eeeeee;
            }
        </style>
    </head>
    <body>

    <h2>Student Performance Report</h2>

    <table>
    <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Branch</th>
        <th>Score</th>
        <th>Status</th>
    </tr>
    """)

    for record in filtered_records:

        file.write("<tr>")

        for key in ["ID", "Name", "Branch", "Score", "Status"]:

            file.write(
                "<td>" + html.escape(str(record[key])) + "</td>"
            )

        file.write("</tr>")

    file.write("""
    </table>
    </body>
    </html>
    """)

print("HTML report created successfully!")


# STEP 9: FINAL STATUS

print("\n===== ETL PIPELINE COMPLETED =====")

print("Input File: students.csv")
print("JSON Output: students.json")
print("XML Output: students.xml")
print("HTML Output: students.html")

print("Records Before Filtering:", len(records))
print("Records After Filtering:", len(filtered_records))
