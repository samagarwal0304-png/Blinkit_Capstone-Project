
import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import ols_report, fmt
from part_a import clean_orders


def run_part_c():

    # Load the same cleaned data used in Parts A and B
    df, _, _ = clean_orders()

    # C.1 — Check predictor correlations
    predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
        "riders_per_open_order"
    ]

    correlation = df[predictors].corr()

    corr_riders_evening_peak = correlation.loc[
        "riders_per_open_order", "evening_peak"
    ]

    corr_items_distance = correlation.loc[
        "items", "distance_km"
    ]

    # Fit the full model with all five predictors
    full_table, full_r2, full_n = ols_report(
        df[predictors], df["delivery_min"]
    )

    full_model_coef_evening_peak = full_table.loc[
        "evening_peak", "coef"
    ]

    full_model_coef_riders = full_table.loc[
        "riders_per_open_order", "coef"
    ]

    # Fit the final model without riders_per_open_order
    final_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg"
    ]

    final_table, model_r2, model_n = ols_report(
        df[final_predictors], df["delivery_min"]
    )

    # Save regression table with exact required header and row order
    os.makedirs("outputs", exist_ok=True)

    regression_csv = final_table.reset_index()
    regression_csv.columns = [
        "term", "coef", "std_err", "t", "p_value"
    ]

    regression_csv.to_csv(
        "outputs/part_c_regression.csv",
        index=False,
        float_format="%.4f"
    )

    # Extract final model coefficients
    coef_intercept = final_table.loc["intercept", "coef"]
    coef_items = final_table.loc["items", "coef"]
    coef_distance_km = final_table.loc["distance_km", "coef"]
    coef_evening_peak = final_table.loc["evening_peak", "coef"]
    coef_fruits_veg = final_table.loc["fruits_veg", "coef"]

    # C.2 — Estimate minutes saved by the three fixes
    fixes = {
        "evening_peak_capacity":
            coef_evening_peak * int(df["evening_peak"].sum()),

        "fruits_veg_picking":
            coef_fruits_veg * int(df["fruits_veg"].sum()),

        "shorter_radius_0_5km":
            coef_distance_km * 0.5 * model_n
    }

    # Rank fixes from largest to smallest estimated minutes saved
    ranked_fixes = sorted(
        fixes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # Predict delivery time for every clean order
    def predict_order(row):
        return (
            coef_intercept
            + coef_items * row["items"]
            + coef_distance_km * row["distance_km"]
            + coef_evening_peak * row["evening_peak"]
            + coef_fruits_veg * row["fruits_veg"]
        )

    df["prediction"] = df.apply(predict_order, axis=1)

    # Residual = actual delivery time - predicted delivery time
    df["residual"] = df["delivery_min"] - df["prediction"]

    # Mean residual by cluster, highest first
    residual_table = (
        df.groupby("cluster")["residual"]
        .mean()
        .reset_index()
        .sort_values("residual", ascending=False)
        .reset_index(drop=True)
    )

    residual_table.to_csv(
        "outputs/part_c_residual_by_cluster.csv",
        index=False,
        float_format="%.4f"
    )

    # Flag clusters with mean residual above +0.5 minutes
    flagged = sorted(
        residual_table.loc[
            residual_table["residual"] > 0.5, "cluster"
        ].tolist()
    )

    clusters_flagged = "; ".join(flagged) if flagged else "none"

    top_residual_cluster = residual_table.iloc[0]["cluster"]
    top_residual_cluster_mean = residual_table.iloc[0]["residual"]

    # Required results in exact order
    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,

        "full_model_r2": full_r2,
        "full_model_coef_evening_peak": full_model_coef_evening_peak,
        "full_model_coef_riders": full_model_coef_riders,

        "model_n": model_n,
        "model_r2": model_r2,

        "coef_intercept": coef_intercept,
        "p_intercept": final_table.loc["intercept", "p_value"],

        "coef_items": coef_items,
        "p_items": final_table.loc["items", "p_value"],

        "coef_distance_km": coef_distance_km,
        "p_distance_km": final_table.loc["distance_km", "p_value"],

        "coef_evening_peak": coef_evening_peak,
        "p_evening_peak": final_table.loc["evening_peak", "p_value"],

        "coef_fruits_veg": coef_fruits_veg,
        "p_fruits_veg": final_table.loc["fruits_veg", "p_value"],

        "fix_rank_1": ranked_fixes[0][0],
        "fix_rank_1_minutes_saved": ranked_fixes[0][1],

        "fix_rank_2": ranked_fixes[1][0],
        "fix_rank_2_minutes_saved": ranked_fixes[1][1],

        "fix_rank_3": ranked_fixes[2][0],
        "fix_rank_3_minutes_saved": ranked_fixes[2][1],

        "clusters_flagged_residual_gt_0_5": clusters_flagged,
        "top_residual_cluster": top_residual_cluster,
        "top_residual_cluster_mean": top_residual_cluster_mean
    }

    # Save results
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part C completed!")
    print("\nPart C results:")
    print(open("outputs/part_c_results.txt").read())


if __name__ == "__main__":
    run_part_c()
