# KPI Tree — Blinkit 10-Minute Delivery SLA

## 1. North Star Metric

**On-time delivery rate: 77.9025%**

Formula: `mean(on_time) × 100`, where `on_time = 1` when `delivery_min <= 10`, otherwise `0`.

Owner: Delivery Operations Lead.

This measures the percentage of cleaned orders delivered within the promised 10 minutes.

## 2. Influencing Metrics

| Metric | Formula | Current value | How it affects the North Star | Owner |
|---|---|---:|---|---|
| Evening peak share | `evening_peak_orders / rows_clean × 100` | 31.5663% | Higher evening demand can increase workload and delays, reducing on-time delivery. | City Operations Manager |
| Fruits & Vegetables share | `fruits_veg_orders / rows_clean × 100` | 21.6510% | A higher share of these orders may affect picking and handling time, influencing delivery speed. | Category Operations Manager |
| Average daily order volume | `rows_clean / distinct_order_dates` | 311.93 orders/day | Higher daily order volume can put pressure on store and delivery capacity. | Demand Planning Manager |

## 3. Guardrail Metrics

| Guardrail | Formula | Current value | Why it matters | Owner |
|---|---|---:|---|---|
| Strict on-time delivery rate | `mean(on_time_strict) × 100`, where `delivery_min < 10` | 65.0905% | Improving the main KPI must not hide a decline in orders delivered in less than 10 minutes. | SLA Performance Manager |
| Median delivery time | `median(delivery_min)` | 9.0000 minutes | The median checks the typical delivery time and helps ensure that improvements are not limited to a small group of orders. | Delivery Operations Lead |
| Blank delivery-time share | `blank_delivery_min / rows_after_dedupe × 100` | 2.9556% | Reducing reported delivery times should not come at the cost of incomplete delivery records. | Data Quality Analyst |

## 4. Interpretation

This KPI tree is **descriptive** because it explains the current on-time delivery performance and the metrics associated with it. Part C adds correlation and regression analysis to investigate relationships and estimate the possible impact of operational improvements.