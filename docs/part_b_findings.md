
# Part B — Where the Delivery SLA Breaks

## 1. Three worst-performing cluster and time-band cells

The three weakest cells, considering only cells with at least 150 orders, are:

| Rank | Cell | Orders | On-time % | Mean delivery (min) |
|---|---|---:|---:|---:|
| 1 | Andheri \| Evening | 472 | 8.2627 | 13.6377 |
| 2 | Koramangala \| Evening | 484 | 30.5785 | 11.8079 |
| 3 | Whitefield \| Lunch | 367 | 51.4986 | 10.4741 |
| 4 | Powai \| Evening | 466 | 70.1717 | 9.4871 |

The three bottleneck cells contain 1,323 orders, approximately 15.15% of the 8,734 cleaned orders.

The third-lowest cell has an on-time rate of 51.4986%, while the fourth-lowest has 70.1717%. This is a difference of 18.6731 percentage points, indicating a clear gap between the three weakest cells and the next cell.

Andheri Evening is the most serious problem: only 8.2627% of its orders meet the 10-minute threshold.

## 2. Lowest-performing time band, category and cluster

- **Time band:** Evening has the lowest on-time rate at 54.2256%, with a mean delivery time of 10.4918 minutes.
- **Category:** Fruits & Vegetables has the lowest on-time rate at 62.8239%, with a mean delivery time of 9.9476 minutes.
- **Cluster:** Andheri has the lowest overall on-time rate at 64.9351%, with a mean delivery time of 9.6446 minutes.

Cluster averages hide important differences within each cluster. For example, Andheri's overall on-time rate is 64.9351%, but its Evening cell is only 8.2627%. Therefore, looking at cluster averages alone would hide the severity of the evening problem.

## 3. The 10-minute boundary

The main on-time definition is delivery time less than or equal to 10 minutes (`delivery_min <= 10`). The strict definition is delivery time below 10 minutes (`delivery_min < 10`).

Part A reports 77.9025% on-time under the inclusive definition and 65.0905% under the strict definition, a difference of 12.8120 percentage points.

Orders taking exactly 10 minutes are counted as on-time under the inclusive definition but not under the strict definition. The boundary must therefore be stated whenever the KPI is reported.

## 4. Welch's one-tailed test 1: Bottleneck cells

**Question:** Are average delivery times outside the three bottleneck cells lower than average delivery times inside them?

- H0: Mean delivery time outside the bottleneck cells is greater than or equal to the mean inside them.
- H1: Mean delivery time outside the bottleneck cells is lower than the mean inside them.
- Mean outside bottlenecks (a): 8.1374 minutes.
- Mean inside bottlenecks (b): 12.0907 minutes.
- t-statistic: -52.8482.
- Degrees of freedom: 1676.2445.
- One-tailed p-value: displayed as 0.0000 to four decimal places.
- Decision at alpha = 0.05: Reject H0.

The results provide strong evidence that delivery times are higher in the three bottleneck cells.

**Type I error:** We could reject H0 even though the true average delivery time outside the bottlenecks is not lower than the average inside them.

There is an important limitation: the three weakest cells were selected using the same dataset before testing them. This selection makes the difference look more extreme and means the p-value may overstate the strength of independent statistical evidence. The test should be treated as exploratory rather than as an independent confirmation.

## 5. Welch's one-tailed test 2: Thane versus Powai

**Question:** Is Thane's average delivery time lower than Powai's?

- H0: Mean delivery time in Thane is greater than or equal to mean delivery time in Powai.
- H1: Mean delivery time in Thane is lower than mean delivery time in Powai.
- Mean Thane delivery time (a): 8.2602 minutes.
- Mean Powai delivery time (b): 8.3104 minutes.
- t-statistic: -0.6139.
- Degrees of freedom: 2882.7790.
- One-tailed p-value: 0.2697.
- Decision at alpha = 0.05: Do not reject H0.

The sample mean for Thane is slightly lower, but the difference is not statistically significant at the 5% level. Not rejecting H0 does not prove that the two clusters have equal delivery times.

**Type II error:** We could fail to reject H0 even if Thane's true average delivery time is lower than Powai's.

## 6. Interpretation and limitations

The cell-level analysis identifies where the delivery SLA performs poorly, but it does not establish why those delays occur. A possible lurking variable is rider availability or workload at individual stores, which could influence both order volume and delivery time.

The patterns show association, not causation. Further operational investigation and controlled testing are needed before attributing the delays to a specific cause.
