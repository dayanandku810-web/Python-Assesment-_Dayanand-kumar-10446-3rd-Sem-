#  Unit: 4 | Question: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re


def generate_sample_log(path: Path) -> None:
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login succeeded",
        "Cache miss on key session",
        "Database connection timeout",
        "Disk usage above threshold",
        "Request completed normally",
        "Retrying payment gateway",
    ]
    lines = []
    for i in range(1, 25):
        lvl = levels[i % len(levels)]
        msg = messages[i % len(messages)]
        lines.append(f"2026-12-18 10:{i:02d}:00 [{lvl}] {msg} (req={i})\n")
    with path.open("w", encoding="utf-8") as f:
        f.writelines(lines)


def main() -> None:
    base = Path(__file__).parent
    log_path = base / "server.log"
    report_path = base / "report.txt"
    audit_path = base / "audit.txt"

    generate_sample_log(log_path)

    with log_path.open("r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    words = re.findall(r"[A-Za-z0-9_]+", content.lower())
    severity_counts = Counter(re.findall(r"\[(INFO|WARNING|ERROR)\]", content))
    top_5 = Counter(w for w in words if w not in {"info", "warning", "error", "req"}).most_common(5)

    report = [
        "Server Log Analysis Report",
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(content)}",
        f"Severity counts: {dict(severity_counts)}",
        f"Top 5 words: {top_5}",
    ]
    with report_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")

    with audit_path.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} | analyzed {log_path.name} | lines={len(lines)}\n")

    print("\n".join(report))


if __name__ == "__main__":
    main()