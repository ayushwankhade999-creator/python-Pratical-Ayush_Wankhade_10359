# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
THRESHOLD = 60

ROWS = [
    (1, "Aarav", "CSE", 82, "Pass"), (2, "Diya", "ECE", 74, "Pass"),
    (3, "Kabir", "CSE", 55, "Fail"), (4, "Meera", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 48, "Fail"), (6, "Sana", "CSE", 67, "Pass"),
    (7, "Tanvi", "ME", 73, "Pass"), (8, "Uday", "ECE", 59, "Fail"),
    (9, "Vikram", "ME", 88, "Pass"), (10, "Yash", "CSE", 95, "Pass"),
    (11, "Zoya", "ECE", 63, "Pass"), (12, "Ishaan", "ME", 41, "Fail"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(ROWS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        return [{**r, "ID": int(r["ID"]), "Score": float(r["Score"])} for r in csv.DictReader(f)]


def summarize(records):
    scores = [r["Score"] for r in records]
    print(f"Records: {len(scores)} | Mean: {sum(scores)/len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
    groups = defaultdict(list)
    for r in records:
        groups[r["Branch"]].append(r["Score"])
    print("Per-branch statistics:")
    for b, s in groups.items():
        print(f"  {b:<4} count={len(s)} mean={sum(s)/len(s):.2f} min={min(s)} max={max(s)}")


def export_json(records):
    with open("students.json", "w") as f:
        json.dump(records, f, indent=4)


def export_xml(records):
    root = ET.Element("students")
    for r in records:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write("students.xml", encoding="utf-8", xml_declaration=True)


def export_html(records):
    rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>\n"
        for r in records)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body {{font-family: Arial, sans-serif; margin: 30px;}}
 table {{border-collapse: collapse; width: 60%;}}
 th {{background: #2c3e50; color: white; padding: 8px;}}
 td {{border: 1px solid #ccc; padding: 8px; text-align: center;}}
 tr:nth-child(even) {{background: #f2f2f2;}}
</style></head><body>
<h2>Students scoring {THRESHOLD}+ </h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}</table></body></html>"""
    with open("students.html", "w") as f:
        f.write(html)


if __name__ == "__main__":
    create_csv()
    data = read_csv()
    summarize(data)
    filtered = [r for r in data if r["Score"] >= THRESHOLD]
    print(f"{len(filtered)} records have Score >= {THRESHOLD}")
    export_json(filtered)
    export_xml(filtered)
    export_html(filtered)
    print("Exported: students.json, students.xml, students.html")
