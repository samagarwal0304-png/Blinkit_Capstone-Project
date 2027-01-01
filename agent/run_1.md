# Guided AI run

## Exact prompt

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Exact AI response

# **Blinkit Delivery SLA Insight Report**

Mumbai & Bengaluru | Synthetic project dataset | December 2026

## **1. Executive summary**

Blinkit's 10-minute delivery promise is breaking most severely during the **evening peak**, with the sharpest problem appearing in the Andheri cluster.

The project analysed 9,060 raw order records, of which 8,734 remained after cleaning.

# **77.90%**

**Inclusive on-time rate**

Delivered within 10 minutes (≤10)

# **65.09%**

**Strict on-time rate**

Delivered under 10 minutes (

This means the strict measure shows that approximately 35% of cleaned orders did not meet the under-10-minute target.

**Main conclusion:** Evening capacity, delivery distance and fruits-and-vegetables picking are the three strongest improvement opportunities identified by the project.

## **2. Where is the promise breaking?**

### **A. Worst-performing cluster and time combinations**

| Rank | Cluster and time      | On-time rate |
| ---- | --------------------- | ------------ |
| 1    | Andheri – Evening     | **8.2627%**  |
| 2    | Koramangala – Evening | Not supplied |
| 3    | Whitefield – Lunch    | Not supplied |

Andheri–Evening is the clearest hotspot. Only 8.2627% of orders in this cell met the on-time definition used in the project.

The exact percentages for the second- and third-worst cells are unavailable in the grounding pack.

### **B. Performance by time band**

**Evening**

# **54.2256%**

Lowest-performing band

On-time percentage

Evening is the weakest time band, supporting the need to investigate rider capacity and order volumes during peak demand.

### **C. Performance by product category**

| Category            | On-time rate |
| ------------------- | ------------ |
| Fruits & Vegetables | **62.8239%** |

Fruits and Vegetables is the lowest-performing category. Picking and preparation delays are a potential operational area to investigate.

### **D. Performance by cluster**

| Cluster | On-time rate |
| ------- | ------------ |
| Andheri | **64.9351%** |

Andheri is the lowest-performing cluster overall.

The combination of its low cluster performance, extremely poor evening cell performance and positive regression residual makes it the most important investigation area.

**Mumbai vs Bengaluru:** The supplied results identify Andheri in Mumbai and Koramangala and Whitefield in Bengaluru as important hotspots. However, the grounding pack does not provide enough figures to calculate an accurate city-wide Mumbai-versus-Bengaluru comparison.

## **3. Important statistical findings**

### **A. Correlation analysis**

Correlation: riders per open order vs evening peak

# **-0.9607**

Strong negative association

This indicates a strong negative relationship between rider availability per open order and evening peak conditions.

In simple terms, evening demand and rider availability appear closely connected. This supports investigating rider capacity during evening periods.

However, correlation does not prove that insufficient rider capacity alone causes delivery delays.

### **B. Regression analysis**

| Measure                  | Result  |
| ------------------------ | ------- |
| Final model R-squared    | 0.6790  |
| Distance coefficient     | +2.0674 |
| Evening peak coefficient | +2.5454 |

**What does this mean?**

- R-squared of 0.6790 means the model explains approximately 67.9% of the variation in delivery time in the analysed dataset.
- Distance has a positive coefficient of 2.0674.
- Evening peak has a positive coefficient of 2.5454.

Both distance and evening peak are positively associated with delivery time in the fitted model.

The coefficient units and full regression specification are not included in the grounding pack, so these numbers should not be interpreted as guaranteed additional minutes per kilometre or per order.

### **C. Residual analysis**

Residuals measure the difference between actual and model-predicted delivery time.

**Andheri mean residual**

# **+0.9345 minutes**

Above +0.5-minute investigation threshold

Actual delivery time was higher than the model predicted, on average.

This is important because distance and evening demand do not explain everything.

Andheri may have additional operational issues that the current regression model does not capture. These should be investigated rather than assuming that increasing rider capacity will solve every problem.

### **D. Hypothesis testing**

| Test   | One-tailed p-value | Interpretation |
| ------ | ------------------ | -------------- |
| Test 1 | 0.0000\*           | Below 0.05     |
| Test 2 | 0.2697             | Above 0.05     |

*Test 1's value is rounded to four decimal places; it is not necessarily exactly zero.*

At a 5% significance level:

- Test 1 supports rejecting its null hypothesis.
- Test 2 does not provide sufficient evidence to reject its null hypothesis.

The specific hypotheses and test variables are unavailable in the supplied grounding pack, so stronger conclusions about what these tests establish would be inappropriate.

## **4. Three operational fixes to prioritise**

The following priorities combine estimated savings with the severity of the observed bottlenecks.

[In This Economy: 10 Minutes Or Bust — The Dark Side Of Fast Groceries](https://images.openai.com/static-rsc-4/DXojBR8vgE_MJ5pXu5iS4CRdFlq5Gr88yfr6jU3ZBcLQ4bLnyeAhOk9oypwV1aEfhrTJbYxrJo_xdQ2fen3WRH8fcMrEOacICh3hi_jN1iDJPstJx7xCLx1K1dwf9JD8exowxUbJLi_qdhsjHqUjeDNJseHDyIK3ysuXh9HSfpQ?purpose=inline)

Priority 1

**Reduce delivery radius to 0.5 km**

# **9,028.5037 minutes**

Estimated minutes saved

**Why this should come first:**

Distance has a positive regression coefficient of +2.0674. Shorter delivery distances could reduce last-mile travel time.

**Recommended action:**

- Review service boundaries around poorly performing stores.
- Identify orders falling outside the proposed 0.5 km radius.
- Evaluate whether closer fulfilment locations can serve those customers.
- Check customer coverage and store capacity before changing boundaries.

**Evidence:** Highest estimated savings in the project.

[Race to 10-Minute Delivery: How Quick Commerce Is Transforming India's Grocery Market – Outlook Business](https://images.openai.com/static-rsc-4/XT73-zT2PRKpaEz9WGQsaxaZE8Q-HgCwZ3Kl-rGQOZSlBiYzBD_vApU7voKx7VsiSLcmYK0O-o7rC99q9ZJS1ekgB5deuPeZ90wCAT-6qlqwt42_SxBN7Xeo4aLuj6pWWrgKDDV9FZurajUlScGnOvF-irwaQqDq8Upn85DjhSk?purpose=inline)

Priority 2

**Increase evening peak capacity**

# **7,017.7456 minutes**

Estimated minutes saved

**Why this should come second:**

Evening has the lowest on-time rate at 54.2256%.

The strong negative correlation of -0.9607 also highlights the relationship between evening peak conditions and rider availability per open order.

**Recommended action:**

- Forecast evening order demand by cluster.
- Review rider availability and store staffing.
- Align staffing with expected demand.
- Monitor waiting time and order backlogs.

**Evidence:** Lowest-performing time band and second-highest estimated savings.

[CHAIN-TRACE fruit and vegetable Solution](https://images.openai.com/static-rsc-4/KB3qJWc4jbvBJYWjOEpTvKaNCh2TSbS0OAqRw58yXOfS9TIna7f5CSfzmCtqoRPgQdZFZWvVWXh5oDLllKCLcDdBh7_6QG8o5rYNVHOvH6ZfqtI4-A_-ySAVXddWOq2wCKGZjGgvNfwIzEa_fIOV_9NRU5VamvtV0D_BeDiruHA?purpose=inline)

Priority 3

**Improve Fruits & Vegetables picking**

# **2,960.5123 minutes**

Estimated minutes saved

**Why this should come third:**

Fruits & Vegetables has the lowest category-level on-time rate at 62.8239%.

**Recommended action:**

- Review product placement and picking routes.
- Improve organisation of frequently ordered produce.
- Monitor picking and packing time separately.
- Identify frequently unavailable or difficult-to-locate products.

**Evidence:** Lowest-performing category and third-highest estimated savings.

These estimated savings are model-based outputs. They are not guaranteed results, and the three estimates should not automatically be added together because their effects may overlap.

## **5. Evidence supporting the recommendations**

| Operational problem        | Supporting evidence                           | Proposed response                |
| -------------------------- | --------------------------------------------- | -------------------------------- |
| Long delivery distances    | Distance coefficient +2.0674                  | Shorter delivery radius          |
| Evening capacity pressure  | 54.2256% evening on-time; correlation -0.9607 | Evening capacity planning        |
| Category-level delays      | Fruits & Vegetables at 62.8239%               | Improve picking process          |
| Unexplained Andheri delays | +0.9345-minute residual                       | Additional cluster investigation |

The first three fixes address the largest identified improvement opportunities. The Andheri residual should be investigated alongside their evaluation.

## **6. Limitations, assumptions and next steps**

**Limitations**

1. The dataset is synthetic and does not represent verified live Blinkit performance.
2. Regression identifies associations, not causal relationships.
3. Exact figures for all cluster/time combinations are not available in the grounding pack.
4. The regression specification and coefficient units are unavailable.
5. Estimated minutes saved are not guaranteed operational savings.
6. The analysis does not establish whether the proposed changes are financially or operationally feasible.

**Recommended next steps**

1. Validate the findings using actual, anonymised and aggregated operational data.
2. Investigate Andheri's additional unexplained delays.
3. Review Koramangala and Whitefield separately, especially their identified weak time periods.
4. Conduct controlled operational pilots for the three proposed improvements.
5. Compare on-time performance, picking time, rider availability and customer experience before and after each pilot.
6. Require regional operations approval before implementation.

## **7. Final recommendation to the regional operations director**

## **What should operations do first?**

**1. Reduce delivery distance:** Highest estimated opportunity at 9,028.5037 minutes saved.

**2. Strengthen evening capacity:** Address the weakest time band and its rider-availability relationship.

**3. Improve Fruits & Vegetables picking:** Target the lowest-performing product category.

**Special attention: Andheri**

Andheri–Evening has an exceptionally low 8.2627% on-time rate and a +0.9345-minute mean residual. It should be the first cluster investigated during the operational review.

**Bottom line:** The biggest opportunities lie in reducing last-mile distance, managing evening demand and improving in-store picking. Operations should prioritise these three interventions while investigating Andheri's unexplained delays and validating the expected benefits through controlled pilots.

*All project figures above come exclusively from the supplied synthetic grounding pack. No live Blinkit operational data has been accessed.*