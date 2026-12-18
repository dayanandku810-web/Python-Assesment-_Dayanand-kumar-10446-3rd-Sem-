# Unit: 4 | Question: 4.2

from collections import defaultdict
import csv
import json
from pathlib import Path
import xml.etree.ElementTree as ET


def main() -> None:
    base = Path(__file__).parent
    csv_path = base / "records.csv"

    sample_rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        ["1", "Aarav", "CSE", "88", "Pass"],
        ["2", "Diya", "ECE", "92", "Pass"],
        ["3", "Rohan", "CSE", "64", "Pass"],
        ["4", "Meera", "ME", "45", "Fail"],
        ["5", "Kabir", "CSE", "79", "Pass"],
        ["6", "Ananya", "ECE", "58", "Fail"],
        ["7", "Vikram", "ME", "83", "Pass"],
        ["8", "Neha", "CSE", "95", "Pass"],
        ["9", "Dev", "ECE", "71", "Pass"],
        ["10", "Tara", "ME", "52", "Fail"],
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(sample_rows)

    with csv_path.open("r", encoding="utf-8") as f:
        records = list(csv.DictReader(f))

    grouped_scores = defaultdict(list)
    for r in records:
        r["Score_num"] = float(r["Score"])
        grouped_scores[r["Branch"]].append(r["Score_num"])

    summary = {
        branch: {
            "count": len(scores),
            "mean": round(sum(scores) / len(scores), 2),
            "min": min(scores),
            "max": max(scores),
        }
        for branch, scores in grouped_scores.items()
    }

    threshold = 70.0
    filtered = [
        {k: v for k, v in r.items() if k != "Score_num"}
        for r in records
        if r["Score_num"] >= threshold
    ]

    with (base / "output.json").open("w", encoding="utf-8") as f:
        json.dump({"summary": summary, "filtered": filtered}, f, indent=2)

    root = ET.Element("records")
    for r in filtered:
        elem = ET.SubElement(root, "student")
        for k, v in r.items():
            child = ET.SubElement(elem, k)
            child.text = str(v)
    ET.ElementTree(root).write(base / "output.xml", encoding="utf-8", xml_declaration=True)

    rows_html = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html = (
        "<html><body><h2>Filtered Records (Score >= 70)</h2>"
        "<table border='1' cellpadding='6'><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
        f"{rows_html}</table></body></html>"
    )
    (base / "report.html").write_text(html, encoding="utf-8")
    print("ETL complete. Summary:", summary)


if __name__ == "__main__":
    main()