
import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean_orders


def make_summary(df, column):
    result = (
        df.groupby(column)
        .agg(
            orders=("on_time", "count"),
            on_time_pct=("on_time", "mean"),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    result["on_time_pct"] *= 100

    return result.sort_values(
        "on_time_pct"
    ).reset_index(drop=True)


def run_part_b():

    # Reuse the exact cleaning process from Part A
    df, _, _ = clean_orders()

    # Create cluster + time-band cells
    df["cell"] = df["cluster"] + " | " + df["band"]

    # Create all four summary tables
    cell_table = make_summary(df, "cell")
    band_table = make_summary(df, "band")
    category_table = make_summary(df, "category")
    cluster_table = make_summary(df, "cluster")

    # Keep cells with at least 150 orders
    cell_table = cell_table[
        cell_table["orders"] >= 150
    ].reset_index(drop=True)

    # Save CSV files with exact required formatting
    os.makedirs("outputs", exist_ok=True)

    cell_table.to_csv(
        "outputs/part_b_cell_table.csv",
        index=False,
        float_format="%.4f"
    )

    band_table.to_csv(
        "outputs/part_b_band_table.csv",
        index=False,
        float_format="%.4f"
    )

    category_table.to_csv(
        "outputs/part_b_category_table.csv",
        index=False,
        float_format="%.4f"
    )

    cluster_table.to_csv(
        "outputs/part_b_cluster_table.csv",
        index=False,
        float_format="%.4f"
    )

    # Identify the three worst cells
    top_three = cell_table.head(3)

    # Fourth-lowest cell
    fourth = cell_table.iloc[3]

    bottleneck_cells = top_three["cell"].tolist()

    # Orders inside and outside the three bottleneck cells
    bottleneck_mask = df["cell"].isin(bottleneck_cells)

    bottleneck_orders = int(bottleneck_mask.sum())

    outside_delivery = df.loc[
        ~bottleneck_mask, "delivery_min"
    ]

    inside_delivery = df.loc[
        bottleneck_mask, "delivery_min"
    ]

    # Welch Test 1:
    # Outside bottlenecks (a) versus inside bottlenecks (b)
    test1 = welch_test(outside_delivery, inside_delivery)

    # Welch Test 2:
    # Thane (a) versus Powai (b)
    thane_delivery = df.loc[
        df["cluster"] == "Thane", "delivery_min"
    ]

    powai_delivery = df.loc[
        df["cluster"] == "Powai", "delivery_min"
    ]

    test2 = welch_test(thane_delivery, powai_delivery)

    # Required results in exact order
    results = {
        "cells_with_150_or_more": len(cell_table),

        "bottleneck_1": top_three.iloc[0]["cell"],
        "bottleneck_1_on_time_pct": top_three.iloc[0]["on_time_pct"],

        "bottleneck_2": top_three.iloc[1]["cell"],
        "bottleneck_2_on_time_pct": top_three.iloc[1]["on_time_pct"],

        "bottleneck_3": top_three.iloc[2]["cell"],
        "bottleneck_3_on_time_pct": top_three.iloc[2]["on_time_pct"],

        "fourth_lowest_cell": fourth["cell"],
        "fourth_lowest_on_time_pct": fourth["on_time_pct"],

        "lowest_band": band_table.iloc[0]["band"],
        "lowest_band_on_time_pct": band_table.iloc[0]["on_time_pct"],

        "lowest_category": category_table.iloc[0]["category"],
        "lowest_category_on_time_pct": category_table.iloc[0]["on_time_pct"],

        "lowest_cluster": cluster_table.iloc[0]["cluster"],
        "lowest_cluster_on_time_pct": cluster_table.iloc[0]["on_time_pct"],

        "bottleneck_orders": bottleneck_orders,

        "test1_mean_a": test1[0],
        "test1_mean_b": test1[1],
        "test1_t": test1[2],
        "test1_df": test1[3],
        "test1_p_one_tail": test1[4],
        "test1_reject_h0": test1[4] < 0.05,

        "test2_mean_a": test2[0],
        "test2_mean_b": test2[1],
        "test2_t": test2[2],
        "test2_df": test2[3],
        "test2_p_one_tail": test2[4],
        "test2_reject_h0": test2[4] < 0.05
    }

    # Save results
    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part B completed!")
    print("\nPart B results:")
    print(open("outputs/part_b_results.txt").read())


if __name__ == "__main__":
    run_part_b()
