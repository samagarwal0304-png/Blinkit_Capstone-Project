
# Part C — Recommendation: Three Fixes for Delivery Delays

## 1. Recommended fixes in priority order

The regression model estimates the following total minutes saved by each proposed fix:

| Recommended priority | Fix | Estimated minutes saved |
|---|---|---:|
| 1 | evening_peak_capacity | 7,017.7456 |
| 2 | shorter_radius_0_5km | 9,028.5037 |
| 3 | fruits_veg_picking | 2,960.5123 |

Although shorter_radius_0_5km has the highest estimated saving, evening_peak_capacity should be implemented first. Part B showed that two of the three worst-performing cells were Evening cells: Andheri | Evening (8.2627% on-time) and Koramangala | Evening (30.5785% on-time). Increasing capacity during evening peak hours directly addresses these bottlenecks.

The second priority is shorter_radius_0_5km. The distance coefficient is 2.0674, so reducing the delivery radius by 0.5 km gives an estimated saving of 2.0674 × 0.5 × 8,734 = 9,028.5037 minutes across the modelled orders. This is the largest estimated saving, but implementing a shorter radius may require changes to service coverage and order allocation.

The third priority is fruits_veg_picking. Fruits & Vegetables had the lowest category on-time percentage in Part B, at 62.8239%. Its coefficient of 1.5656 gives an estimated saving of 1.5656 × 1,891 = 2,960.5123 minutes. Improving picking and preparation for this category directly addresses its weaker performance.

These figures are model-based estimates, not guaranteed savings. The priority order considers the location and nature of the bottlenecks as well as the estimated savings.

## 2. Full model versus final model

The full regression model includes five predictors and has an R-squared of 0.6792. The correlation between riders_per_open_order and evening_peak is -0.9607, indicating a very strong negative relationship between these predictors.

In the full model, the coefficient of evening_peak is 2.7852, while the coefficient of riders_per_open_order is positive at 0.2662. The latter may look unexpected because rider availability and delivery time can be related in more complicated ways. The strong correlation between the predictors makes it difficult to separate their individual effects reliably. This is a multicollinearity concern.

Therefore, riders_per_open_order was removed from the final model. The final model has four predictors and an R-squared of 0.6790, which is only 0.0002 lower than the full model. This very small reduction suggests that removing the highly correlated predictor does not meaningfully reduce the model's explanatory power.

The final model coefficients are:

- Intercept: 2.4396
- Items: 0.3472
- Distance: 2.0674
- Evening peak: 2.5454
- Fruits & Vegetables: 1.5656

All four predictor p-values are displayed as 0.0000 after rounding to four decimal places. This does not mean that the actual p-values are exactly zero.

## 3. Residual analysis

Residuals were calculated as actual delivery time minus predicted delivery time and then averaged by cluster.

Andheri has the highest mean residual at +0.9345 minutes. It is also the only cluster with a mean residual greater than +0.5 minutes.

A positive residual means that the actual delivery time is higher than the model's prediction. Therefore, the model underestimates delivery time in Andheri by approximately 0.9345 minutes on average.

This suggests that factors not included in the model may be affecting Andheri's delivery performance. The model is useful for understanding important patterns, but it does not explain every difference between clusters.

## 4. Randomised A/B test for the first fix

The first recommended fix is increasing capacity during evening peak hours.

To test this, eligible store-evening shifts should be randomly assigned to two groups:

- Control group: Stores continue with their existing evening capacity.
- Test group: Stores receive additional evening operational capacity.

Randomisation should take place at the store-evening-shift level so that orders within the same shift receive the same treatment.

The primary metric will be mean delivery time in minutes. The on-time delivery percentage can also be monitored as a secondary metric.

The hypotheses are:

- H0: Mean delivery time in the test group is greater than or equal to the control group.
- H1: Mean delivery time in the test group is lower than the control group.

The significance level will be 0.05. After collecting sufficient observations, the two groups' mean delivery times can be compared using an appropriate statistical test.

A key caveat is that correlation does not prove causation. The regression identifies relationships in the data, but it cannot establish that increasing evening capacity alone will cause delivery times to fall. The randomised experiment is needed to evaluate the actual effect of the intervention.
