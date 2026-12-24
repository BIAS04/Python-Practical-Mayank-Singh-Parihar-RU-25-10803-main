# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML and HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape
from collections import defaultdict

records = [
    {"ID": 1, "Name": "Aarav", "Category": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Category": "ECE", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Category": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Category": "IT", "Score": 65, "Status": "Pass"},
    {"ID": 5, "Name": "Rohan", "Category": "ECE", "Score": 48, "Status": "Fail"},
    {"ID": 6, "Name": "Anaya", "Category": "CSE", "Score": 81, "Status": "Pass"},
    {"ID": 7, "Name": "Ishaan", "Category": "IT", "Score": 73, "Status": "Pass"},
    {"ID": 8, "Name": "Sara", "Category": "ECE", "Score": 95, "Status": "Pass"},
    {"ID": 9, "Name": "Vivaan", "Category": "CSE", "Score": 57, "Status": "Pass"},
    {"ID": 10, "Name": "Tara", "Category": "IT", "Score": 89, "Status": "Pass"}
]
fieldnames = ["ID", "Name", "Category", "Score", "Status"]

# Create source CSV file.
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

# Extract: read CSV.
with open("students.csv", "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

# Transform: convert data types and keep records scoring at least 60.
for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

cleaned = [row for row in data if row["Score"] >= 60]

# Summary statistics grouped by category.
groups = defaultdict(list)
for row in data:
    groups[row["Category"]].append(row["Score"])

print("===== CATEGORY SUMMARY =====")
for category, scores in groups.items():
    print(category, "Count:", len(scores),
          "Mean:", round(statistics.mean(scores), 2),
          "Min:", min(scores), "Max:", max(scores))

# Load: JSON output.
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

# Load: XML output.
root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# Load: HTML table report.
html = [
    "<!DOCTYPE html><html><head><meta charset='UTF-8'><title>Student Report</title>",
    "<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}",
    "th,td{border:1px solid #999;padding:8px;text-align:left}th{background:#dce8f5}</style>",
    "</head><body><h2>Students Scoring 60 or Above</h2><table><tr>"
]
for field in fieldnames:
    html.append(f"<th>{escape(field)}</th>")
html.append("</tr>")
for row in cleaned:
    html.append("<tr>" + "".join(f"<td>{escape(str(row[field]))}</td>" for field in fieldnames) + "</tr>")
html.append("</table></body></html>")

with open("students.html", "w", encoding="utf-8") as file:
    file.write("\n".join(html))

print("\nCleaned records exported to students.json, students.xml and students.html")
