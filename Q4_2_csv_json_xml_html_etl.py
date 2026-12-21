# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 60

RECORDS = [
    (1, "Aarav Sharma", "CSE", 88, "Pass"),
    (2, "Diya Patel", "ECE", 76, "Pass"),
    (3, "Rohan Verma", "CSE", 45, "Fail"),
    (4, "Sneha Singh", "ME", 92, "Pass"),
    (5, "Karan Mehta", "ECE", 58, "Fail"),
    (6, "Ishita Gupta", "CSE", 81, "Pass"),
    (7, "Vikram Yadav", "ME", 67, "Pass"),
    (8, "Neha Joshi", "CE", 39, "Fail"),
    (9, "Aditya Rao", "CE", 73, "Pass"),
    (10, "Priya Nair", "ECE", 95, "Pass"),
    (11, "Manish Kumar", "ME", 62, "Pass"),
    (12, "Anjali Das", "CSE", 54, "Fail"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return rows


def statistics(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "per_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)} for b, v in sorted(groups.items())},
    }


def export_json(rows, stats):
    with open(os.path.join(BASE, "students_clean.json"), "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "records": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    ET.indent(root)
    ET.ElementTree(root).write(os.path.join(BASE, "students_clean.xml"), encoding="utf-8", xml_declaration=True)


def export_html(rows, stats):
    css = ("body{font-family:Arial,sans-serif;margin:30px;background:#f4f6f8}"
           "h1{color:#1f3b57}table{border-collapse:collapse;width:80%;background:#fff}"
           "th{background:#1f3b57;color:#fff;padding:10px}td{padding:8px;border-bottom:1px solid #ddd;text-align:center}"
           "tr:nth-child(even){background:#eef2f6}")
    body = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>"
        for r in rows)
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>{css}</style></head><body>"
            f"<h1>Students scoring {THRESHOLD}+</h1>"
            f"<p>Total: {stats['count']} | Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']}</p>"
            f"<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>{body}</table></body></html>")
    with open(os.path.join(BASE, "students_report.html"), "w") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    print("Summary statistics (all records):")
    all_stats = statistics(rows)
    print(json.dumps(all_stats, indent=2))
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    stats = statistics(filtered)
    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)
    print(f"\n{len(filtered)} of {len(rows)} records scored >= {THRESHOLD}.")
    print("Generated: students.csv, students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()
