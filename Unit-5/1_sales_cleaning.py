#  Unit: 5 | Question: 5.1

import numpy as np
import pandas as pd


def main() -> None:
    data = {
        "Order_ID": [f"O{i}" for i in range(101, 117)] + ["O101", "O102"],
        "Date": pd.date_range("2026-11-01", periods=16, freq="D").tolist() + [
            pd.Timestamp("2026-11-01"),
            pd.Timestamp("2026-11-02"),
        ],
        "Region": ["North", "South", "East", "West", "North", None, "East", "West",
                   "North", "South", "East", "West", "North", "South", "East", "West",
                   "North", "South"],
        "Category": ["Electronics", "Books", "Home", "Electronics", "Books", "Home",
                     "Electronics", "Books", "Home", "Electronics", "Books", "Home",
                     "Electronics", "Books", "Home", "Electronics", "Electronics", "Books"],
        "Product": ["Mouse", "Novel", "Lamp", "Keyboard", "Guide", "Rug", "Hub", "Atlas",
                    "Clock", "Webcam", "Comic", "Chair", "Mic", "Journal", "Mat", "Stand",
                    "Mouse", "Novel"],
        "Units_Sold": [2, 5, np.nan, 1, 3, 4, 2, np.nan, 1, 2, 6, 1, 3, 4, 2, 1, 2, 5],
        "Unit_Price": [500, 300, 1200, 1500, 400, 2000, np.nan, 600, 800, 2500, 250, 4500,
                       1100, 350, 700, 1800, 500, 300],
    }

    df = pd.DataFrame(data).drop_duplicates(subset=["Order_ID"], keep="first").copy()

    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("High-value orders (.loc):")
    print(df.loc[df["Total_Sales"] >= 1500, ["Order_ID", "Region", "Total_Sales"]])

    print("\nFirst 5 rows, first 4 cols (.iloc):")
    print(df.iloc[:5, :4])

    print("\nGrouped by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\nGrouped by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\nDescribe:")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())


if __name__ == "__main__":
    main()