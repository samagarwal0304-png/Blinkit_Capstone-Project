# Chart Specifications

## Purpose

The following three charts communicate the main findings from Parts B and C. All figures are taken directly from the project's CSV outputs. The dataset is synthetic and does not represent actual Blinkit operational performance.

---

## Chart 1: On-time delivery rate by cluster and time band

**Business question:** Which cluster and time combinations have the weakest delivery performance?

**Chart type:** Horizontal bar chart, sorted from lowest to highest on-time percentage.

**Source:** `outputs/part_b_cell_table.csv`

**X-axis:** On-time delivery rate (%), ranging from 0% to 100%.

**Y-axis:** Cluster and time-band combination.

**Data:**

| Cluster and time | Orders | On-time rate (%) | Mean delivery (minutes) |
|---|---:|---:|---:|
| Andheri - Evening | 472 | 8.2627 | 13.6377 |
| Koramangala - Evening | 484 | 30.5785 | 11.8079 |
| Whitefield - Lunch | 367 | 51.4986 | 10.4741 |
| Powai - Evening | 466 | 70.1717 | 9.4871 |
| HSR Layout - Evening | 458 | 72.0524 | 9.3166 |
| Thane - Evening | 452 | 73.0088 | 9.2854 |
| Whitefield - Evening | 425 | 75.5294 | 9.1506 |
| HSR Layout - Morning | 306 | 89.5425 | 7.7614 |
| Thane - Morning | 338 | 89.9408 | 7.7751 |
| Thane - Lunch | 379 | 90.2375 | 7.8971 |
| Powai - Afternoon | 278 | 90.2878 | 7.7266 |
| Powai - Lunch | 378 | 90.4762 | 7.7169 |
| Koramangala - Lunch | 397 | 90.9320 | 7.8942 |
| Whitefield - Afternoon | 314 | 91.0828 | 7.7006 |
| HSR Layout - Lunch | 374 | 91.4439 | 7.8824 |
| Whitefield - Morning | 341 | 91.4956 | 7.7801 |
| Thane - Afternoon | 280 | 91.7857 | 7.6821 |
| Andheri - Afternoon | 317 | 91.7981 | 7.6877 |
| HSR Layout - Afternoon | 318 | 91.8239 | 7.7327 |
| Andheri - Morning | 297 | 91.9192 | 7.7576 |
| Andheri - Lunch | 377 | 92.0424 | 7.7772 |
| Powai - Morning | 315 | 92.0635 | 7.7968 |
| Koramangala - Morning | 317 | 92.4290 | 7.6120 |
| Koramangala - Afternoon | 284 | 92.6056 | 7.6268 |

**Zero baseline:** The percentage axis must start at zero because bar lengths represent actual percentage values. This avoids exaggerating differences.

**Colour:** Use a colour-blind-friendly sequential scale. Use lower saturation for better-performing cells and stronger saturation for poorer-performing cells. Avoid rainbow colours.

**Key insight:** Andheri Evening is the weakest cell at 8.2627%, followed by Koramangala Evening at 30.5785% and Whitefield Lunch at 51.4986%.

---

## Chart 2: Delivery performance by time band and product category

**Business question:** Which time periods and product categories have the lowest on-time delivery performance?

**Chart type:** Two side-by-side horizontal bar charts:
- Panel A: Performance by time band.
- Panel B: Performance by product category.

**Sources:**
- `outputs/part_b_band_table.csv`
- `outputs/part_b_category_table.csv`

**X-axis:** On-time delivery rate (%), from 0% to 100%.

**Y-axis:** Time band in Panel A and product category in Panel B.

### Panel A: Time-band data

| Time band | Orders | On-time rate (%) | Mean delivery (minutes) |
|---|---:|---:|---:|
| Evening | 2757 | 54.2256 | 10.4918 |
| Lunch | 2272 | 84.6391 | 8.2606 |
| Morning | 1914 | 91.2226 | 7.7476 |
| Afternoon | 1791 | 91.5690 | 7.6935 |

### Panel B: Product-category data

| Category | Orders | On-time rate (%) | Mean delivery (minutes) |
|---|---:|---:|---:|
| Fruits & Vegetables | 1891 | 62.8239 | 9.9476 |
| Dairy & Bread | 2645 | 81.8526 | 8.4019 |
| Snacks & Beverages | 2091 | 81.9703 | 8.4495 |
| Household | 1064 | 82.2368 | 8.3214 |
| Personal Care | 1043 | 82.6462 | 8.3854 |

**Zero baseline:** Both percentage axes should start at zero to make comparisons fair and prevent misleading visual differences.

**Colour:** Use separate, consistent hues for the time-band and category panels. Within each panel, use stronger saturation to highlight weaker performance. Use colour-blind-friendly colours and avoid rainbow palettes.

**Key insight:** Evening has the lowest time-band on-time rate at 54.2256%. Fruits & Vegetables has the lowest category rate at 62.8239%.

---

## Chart 3: Mean regression residual by cluster

**Business question:** Which clusters have actual delivery times that are higher or lower than the model predicts?

**Chart type:** Diverging horizontal bar chart.

**Source:** `outputs/part_c_residual_by_cluster.csv`

**X-axis:** Mean residual (minutes).

**Y-axis:** Cluster.

**Data:**

| Cluster | Mean residual (minutes) |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

**Zero baseline:** The horizontal axis must show zero clearly. Positive residuals mean actual delivery time was higher than predicted, while negative residuals mean actual delivery time was lower than predicted. A zero-centred diverging chart makes this distinction clear.

**Colour:** Use one colour for positive residuals and another colour for negative residuals, with colour-blind-friendly contrast. Use stronger saturation for larger absolute residuals. Avoid rainbow colours.

**Key insight:** Andheri has the highest positive mean residual at +0.9345 minutes, exceeding the project's +0.5-minute investigation threshold. This suggests that the current model does not explain all delivery-time differences in Andheri.

---

## Dashboard layout and filters

Place Chart 1 across the top because it identifies the most serious cluster-and-time bottlenecks. Place Chart 2 below it in two side-by-side panels to compare time-band and category performance. Place Chart 3 at the bottom to highlight unexplained differences between actual and predicted delivery times.

Provide filters for city, cluster, time band and product category where applicable. City filtering should group Andheri, Powai and Thane under Mumbai, and Koramangala, Whitefield and HSR Layout under Bengaluru. Filters should update the relevant charts without changing the underlying verified figures. Show the overall inclusive on-time rate of 77.9025% as a reference KPI.

## Presentation notes

- Use clear chart titles and label all axes with units.
- Display percentages to two decimal places in the final visualisation while retaining four-decimal source values in the supporting data.
- Do not use truncated percentage axes for bar charts.
- Do not imply that regression associations prove operational causes.
- Clearly label all results as findings from a synthetic project dataset.
- Do not present model-estimated savings as guaranteed improvements.
