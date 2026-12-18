#  Unit: 5 | Question: 5.2

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def grade_from_pct(pct: float) -> str:
    if pct >= 90:
        return "A"
    if pct >= 80:
        return "B"
    if pct >= 70:
        return "C"
    if pct >= 60:
        return "D"
    return "F"


def main() -> None:
    rng = np.random.default_rng(42)
    subjects = ["Math", "Physics", "Chemistry", "CS", "English"]
    scores = rng.integers(45, 100, size=(24, len(subjects)))

    df = pd.DataFrame(scores, columns=subjects)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade_from_pct)

    out_dir = Path(__file__).parent

    # (a) Bar chart of subject averages
    subj_avg = df[subjects].mean()
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(subj_avg.index, subj_avg.values, color="#4C72B0")
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average Score")
    ax.set_ylim(0, 105)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.bar_label(bars, fmt="%.1f", padding=3)
    fig.tight_layout()
    fig.savefig(out_dir / "subject_averages.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart of grade distribution with exploded top slice
    grade_counts = df["Grade"].value_counts()
    explode = [0.1 if i == 0 else 0.0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=140)
    ax.set_title("Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(out_dir / "grade_distribution.png", dpi=300)
    plt.close(fig)

    # (c) Histogram of overall percentages
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#55A868", edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Count")
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("Saved 3 charts to", out_dir)


if __name__ == "__main__":
    main()