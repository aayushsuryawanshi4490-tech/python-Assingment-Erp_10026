# Unit 4: File Handling & Introduction to NumPy
# Question 4.1 :- Generate a sample server log file ( server.log ) with at
# least 20 lines containing timestamps, severity levels ( INFO ,
# WARNING , ERROR ), and messages. Using with
# statements and different file modes, parse the file to count
# total lines, words, characters, and each severity level; extract
# the top 5 most frequent words; write a formatted report to
# report.txt ; and append an execution timestamp log to
# audit.txt

# code
from collections import Counter
from datetime import datetime

# Create sample log file
with open("server.log", "w") as f:
    for i in range(20):
        level = ["INFO", "WARNING", "ERROR"][i % 3]
        f.write(f"2026-12-17 10:{i:02d}:00 {level} Server message {i}\n")

# Read and analyze log
with open("server.log", "r") as f:
    data = f.readlines()

words = []
info = 0
warning = 0
error = 0

for line in data:
    parts = line.split()
    words.extend(parts)

    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

top_words = Counter(
    word.lower().strip(".,:") for word in words
    if word.lower() not in ["info", "warning", "error"]
).most_common(5)

report = f"""
SERVER LOG REPORT

Total Lines: {len(data)}
Total Words: {len(words)}
Total Characters: {sum(len(line) for line in data)}

INFO: {info}
WARNING: {warning}
ERROR: {error}

Top 5 Words: {top_words}
"""

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report Generated Successfully")


# Question 4.2 :- Create a CSV file containing at least 10 student/product
# records ( ID, Name, Category/Branch, Score/Price,
# Status ). Using Python's csv , json , and
# xml.etree.ElementTree modules, read the CSV,
# compute summary statistics (mean, min, max, count per
# group), filter records meeting a threshold, and export the
# cleaned output simultaneously as a formatted .json file, a
# structured .xml file, and a styled .html table report

# code
import csv
import json
import xml.etree.ElementTree as ET
import statistics

students = [
    {"ID": 1, "Name": "Rahul", "Branch": "CSE", "Score": 85, "Status": "Pass"},
    {"ID": 2, "Name": "Aman", "Branch": "IT", "Score": 70, "Status": "Pass"},
    {"ID": 3, "Name": "Ravi", "Branch": "CSE", "Score": 45, "Status": "Pass"},
    {"ID": 4, "Name": "Priya", "Branch": "IT", "Score": 90, "Status": "Pass"},
    {"ID": 5, "Name": "Ankit", "Branch": "CSE", "Score": 30, "Status": "Fail"},
    {"ID": 6, "Name": "Neha", "Branch": "IT", "Score": 80, "Status": "Pass"},
    {"ID": 7, "Name": "Karan", "Branch": "CSE", "Score": 65, "Status": "Pass"},
    {"ID": 8, "Name": "Simran", "Branch": "IT", "Score": 75, "Status": "Pass"},
    {"ID": 9, "Name": "Mohit", "Branch": "CSE", "Score": 55, "Status": "Pass"},
    {"ID": 10, "Name": "Pooja", "Branch": "IT", "Score": 95, "Status": "Pass"}
]

# Write CSV
with open("students.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=students[0].keys())
    writer.writeheader()
    writer.writerows(students)

# Read CSV
with open("students.csv", "r") as f:
    records = list(csv.DictReader(f))

for r in records:
    r["ID"] = int(r["ID"])
    r["Score"] = int(r["Score"])

scores = [r["Score"] for r in records]

print("Mean:", statistics.mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Count:", len(scores))

# Filter records
cleaned = [r for r in records if r["Score"] >= 50]

# Export JSON
with open("students.json", "w") as f:
    json.dump(cleaned, f, indent=4)

# Export XML
root = ET.Element("Students")

for r in cleaned:
    student = ET.SubElement(root, "Student")

    for key, value in r.items():
        ET.SubElement(student, key).text = str(value)

ET.ElementTree(root).write("students.xml")

# Export HTML
html = "<html><body><h2>Student Report</h2><table border='1'>"

html += "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th></tr>"

for r in cleaned:
    html += f"<tr><td>{r['ID']}</td><td>{r['Name']}</td>"
    html += f"<td>{r['Branch']}</td><td>{r['Score']}</td></tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("CSV, JSON, XML and HTML files created")
