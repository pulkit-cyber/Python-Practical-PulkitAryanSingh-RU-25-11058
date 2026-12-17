# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 4
# Question    : 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)

import csv
import html
import json
import os
import xml.etree.ElementTree as ET

FOLDER = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(FOLDER, "students.csv")
JSON_FILE = os.path.join(FOLDER, "filtered_students.json")
XML_FILE = os.path.join(FOLDER, "filtered_students.xml")
HTML_FILE = os.path.join(FOLDER, "report.html")

THRESHOLD = 60      # minimum score to be included in the output
FIELDS = ["ID", "Name", "Branch", "Score", "Status"]

SAMPLE_ROWS = [
    ["S01", "Aarav Sharma", "CSE", "88", "Active"],
    ["S02", "Diya Patel", "ECE", "74", "Active"],
    ["S03", "Vivaan Gupta", "ME", "55", "Active"],
    ["S04", "Ananya Singh", "CSE", "92", "Active"],
    ["S05", "  Kabir Das ", "ece", "67", "Inactive"],   # extra spaces, lower case
    ["S06", "Ishita Roy", "ME", "81", "Active"],
    ["S07", "Aditya Rao", "CSE", "48", "Inactive"],
    ["S08", "Meera Pillai", "ECE", "", "Active"],       # missing score
    ["S09", "Arjun Malhotra", "ME", "63", "Active"],
    ["S10", "Sara Thomas", "CSE", "79", "Active"],
    ["S11", "Nikhil Joshi", "ECE", "58", "Active"],
    ["S12", "Pooja Kulkarni", "ME", "95", "Active"],
]


def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        writer.writerows(SAMPLE_ROWS)


def read_and_clean():
    """Read the CSV, remove extra spaces and skip rows without a valid score."""
    records = []
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            row = {key: value.strip() for key, value in row.items()}
            try:
                row["Score"] = int(row["Score"])
            except ValueError:
                print(f"Skipped {row['ID']}: missing or invalid score")
                continue
            row["Branch"] = row["Branch"].upper()
            records.append(row)
    return records


def summarise(records):
    """Mean, min, max and count for every branch."""
    groups = {}
    for record in records:
        groups.setdefault(record["Branch"], []).append(record["Score"])
    return {
        branch: {
            "count": len(scores),
            "mean": round(sum(scores) / len(scores), 2),
            "min": min(scores),
            "max": max(scores),
        }
        for branch, scores in sorted(groups.items())
    }


def export_json(summary, records):
    data = {"threshold": THRESHOLD, "summary_by_branch": summary, "students": records}
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def export_xml(summary, records):
    root = ET.Element("report", threshold=str(THRESHOLD))
    summary_node = ET.SubElement(root, "summary")
    for branch, stats in summary.items():
        ET.SubElement(summary_node, "branch", name=branch,
                      **{key: str(value) for key, value in stats.items()})
    students_node = ET.SubElement(root, "students")
    for record in records:
        student = ET.SubElement(students_node, "student", id=record["ID"])
        for field in FIELDS[1:]:
            ET.SubElement(student, field.lower()).text = str(record[field])
    tree = ET.ElementTree(root)
    ET.indent(tree)
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def html_table(headers, rows):
    head = "".join(f"<th>{html.escape(str(h))}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{html.escape(str(cell))}</td>" for cell in row) + "</tr>\n"
        for row in rows
    )
    return f"<table>\n<tr>{head}</tr>\n{body}</table>"


def export_html(summary, records):
    summary_rows = [[b, s["count"], s["mean"], s["min"], s["max"]] for b, s in summary.items()]
    student_rows = [[r[field] for field in FIELDS] for r in records]
    page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; color: #222; }}
  h1 {{ color: #1f4e79; }}
  table {{ border-collapse: collapse; margin-bottom: 30px; }}
  th, td {{ border: 1px solid #999; padding: 8px 14px; text-align: left; }}
  th {{ background: #1f4e79; color: white; }}
  tr:nth-child(even) {{ background: #eef3f8; }}
</style>
</head>
<body>
<h1>Student Score Report</h1>
<h2>Summary by branch (all valid records)</h2>
{html_table(["Branch", "Count", "Mean", "Min", "Max"], summary_rows)}
<h2>Students scoring {THRESHOLD} or more</h2>
{html_table(FIELDS, student_rows)}
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as file:
        file.write(page)


def main():
    create_csv()
    records = read_and_clean()
    summary = summarise(records)
    selected = [record for record in records if record["Score"] >= THRESHOLD]

    print("\nBranch  Count  Mean   Min  Max")
    for branch, s in summary.items():
        print(f"{branch:<8}{s['count']:<7}{s['mean']:<7}{s['min']:<5}{s['max']}")
    print(f"\n{len(selected)} of {len(records)} students scored {THRESHOLD} or more.")

    export_json(summary, selected)
    export_xml(summary, selected)
    export_html(summary, selected)
    print("Exported: filtered_students.json, filtered_students.xml, report.html")


if __name__ == "__main__":
    main()
