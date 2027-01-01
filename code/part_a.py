import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def clean_orders():

    # 1. Load raw data and record fingerprint
    df = load_csv("data/orders_raw.csv")
    raw_rows = len(df)

    fingerprint = [
        f"orders_raw.csv rows = {raw_rows}",
        f"sum of items = {int(df['items'].sum())}",
        f"sum of store_id = {int(df['store_id'].sum())}"
    ]

    # 2. Remove exact duplicates
    deduplicated = drop_exact_duplicates(df)
    duplicate_rows = raw_rows - len(deduplicated)
    df = deduplicated.copy()
    rows_after_dedupe = len(df)

    # Count defects after deduplication
    blank_delivery_min = int(df["delivery_min"].isna().sum())
    impossible_delivery = int((df["delivery_min"] > 90).sum())
    impossible_distance = int((df["distance_km"] > 10).sum())

    distinct_cluster_spellings_before = count_distinct(df["cluster"])
    distinct_category_spellings_before = count_distinct(df["category"])

    # 3. Standardise cluster names
    cluster_lookup = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout"
    }

    def standardise_cluster(value):
        return cluster_lookup[value.strip().lower()]

    df["cluster"] = df["cluster"].map(standardise_cluster)

    # Standardise category names
    def standardise_category(value):
        value = value.strip().lower()
        value = value.replace(" and ", " & ")
        return value.title()

    df["category"] = df["category"].map(standardise_category)

    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])

    # 4. Calculate medians using valid values before replacement
    valid_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ]
    valid_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ]

    median_valid_delivery = valid_delivery.median()
    median_valid_distance = valid_distance.median()

    # Replace impossible values with their valid medians
    df.loc[df["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
    df.loc[df["distance_km"] > 10, "distance_km"] = median_valid_distance

    # 5. Drop rows with blank delivery times
    df = df.dropna().copy()
    rows_clean = len(df)

    # 6. Create derived columns
    df["order_date"] = pd.to_datetime(
        df["order_ts"]
    ).dt.normalize()

    df["order_hour"] = df["order_ts"].map(
        lambda ts: int(ts[11:13])
    )

    def get_band(hour):
        if 6 <= hour <= 10:
            return "Morning"
        elif 11 <= hour <= 14:
            return "Lunch"
        elif 15 <= hour <= 18:
            return "Afternoon"
        elif 19 <= hour <= 22:
            return "Evening"

    df["band"] = df["order_hour"].map(get_band)

    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    # Required Part A results, in the exact order
    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": rows_clean,
        "distinct_order_dates": count_distinct(df["order_date"]),
        "orders_mumbai": int((df["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((df["city"] == "Bengaluru").sum()),
        "on_time_pct": df["on_time"].mean() * 100,
        "on_time_pct_strict": df["on_time_strict"].mean() * 100,
        "mean_delivery_min": df["delivery_min"].mean(),
        "median_delivery_min": df["delivery_min"].median(),
        "fruits_veg_orders": int(df["fruits_veg"].sum()),
        "evening_peak_orders": int(df["evening_peak"].sum())
    }

    return df, results, fingerprint


if __name__ == "__main__":

    os.makedirs("outputs", exist_ok=True)

    df, results, fingerprint = clean_orders()

    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part A cleaning completed!")
    print("\nFingerprint:")
    print(open("outputs/fingerprint.txt").read())

    print("Part A results:")
    print(open("outputs/part_a_results.txt").read())