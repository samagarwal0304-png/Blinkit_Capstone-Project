# Baseline run

## Exact prompt

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Exact AI response

# **Blinkit: Where the 10-minute promise breaks**

The analysis should focus on **Mumbai vs Bengaluru**, then drill down into individual store clusters to identify exactly where delivery delays originate.

Our project uses the 9,060-row synthetic Blinkit dataset covering six clusters:

- **Mumbai:** Andheri, Powai, Thane.
- **Bengaluru:** Koramangala, Whitefield, HSR Layout.

We should distinguish three things:

1. Where orders are taking longer than 10 minutes.
2. What is causing the delay: picking, store queues, rider availability or travel distance.
3. Which operational changes would reduce late deliveries most effectively.

## **1. Where the promise breaks**

Three major bottlenecks identified

| Priority | Cluster and time      | Orders | On-time rate | Average delivery |
| -------- | --------------------- | ------ | ------------ | ---------------- |
| 1        | Andheri – Evening     | 472    | **8.26%**    | 13.64 min        |
| 2        | Koramangala – Evening | 484    | **30.58%**   | 11.81 min        |
| 3        | Whitefield – Lunch    | 367    | **51.50%**   | 10.47 min        |

The fourth-worst combination is Powai – Evening, at 70.17%.

The gap is significant: Andheri Evening is approximately 61.91 percentage points below Powai Evening.

### **City-level comparison**

| Metric           | Mumbai   | Bengaluru |
| ---------------- | -------- | --------- |
| Orders           | 4,349    | 4,385     |
| On-time rate     | 78.02%   | 77.79%    |
| Average delivery | 8.74 min | 8.73 min  |

This is an important finding: **city-wide averages hide the actual problem.**

Mumbai's main issue is concentrated in Andheri during evening peak hours. Bengaluru has two distinct problem areas: Koramangala during evenings and Whitefield during lunchtime.

### **Cluster-level performance**

| City      | Cluster     | On-time rate |
| --------- | ----------- | ------------ |
| Mumbai    | Andheri     | 64.94%       |
| Mumbai    | Powai       | 84.20%       |
| Mumbai    | Thane       | 85.09%       |
| Bengaluru | Koramangala | 71.86%       |
| Bengaluru | Whitefield  | 76.57%       |
| Bengaluru | HSR Layout  | 85.03%       |

Andheri and Koramangala deserve particular attention, but Whitefield's lunchtime performance shows why looking at cluster averages alone is insufficient.

## **2. Why is this happening?**

The dataset points towards three operational problems.

**A. Evening capacity shortage**

- Andheri and Koramangala experience substantial evening delays.
- Rider availability falls during peak demand.
- Store queues increase, extending the time before orders are dispatched.

**B. Whitefield's lunchtime queue**

- Whitefield experiences a separate lunchtime bottleneck.
- Its lunchtime on-time rate is only 51.50%.
- This needs a time-specific staffing and fulfilment intervention rather than a city-wide solution.

**C. Fruits and Vegetables picking**

- Fruits and Vegetables orders have an on-time rate of 62.82%.
- Other categories generally perform around 82%.
- These orders have an additional picking-time component in the project's data model.

These explanations follow the planted operational drivers in our synthetic dataset. They are not verified measurements of actual Blinkit stores.

## **3. The three fixes operations should make first**

The regression model estimates the following improvements over the four-week period.

**Fix 1 – Reduce delivery radius by 0.5 km**

# **9,028.50**

Estimated minutes saved

Reduce delivery distances through better store-to-customer allocation and catchment planning.

**Fix 2 – Increase evening rider capacity**

# **7,017.75**

Estimated minutes saved

Improve peak-hour capacity, particularly around Andheri and Koramangala.

**Fix 3 – Improve Fruits & Vegetables picking**

# **2,960.51**

Estimated minutes saved

Improve shelf organisation, picking routes and preparation processes for fresh produce.

*These are model-based estimates, not guaranteed savings. They should not be added together as independently validated outcomes.*

### **Recommended implementation order**

Although reducing delivery radius has the highest estimated aggregate savings, I would sequence the operational interventions as follows:

1. **Evening capacity first:** Andheri and Koramangala have the most severe failures. Address the immediate bottleneck.
2. **Delivery radius second:** This has the largest estimated overall opportunity and benefits orders across both cities.
3. **Picking process third:** Standardise fresh-produce picking to reduce avoidable fulfilment delays.

## **4. How should we measure success?**

I would track these KPIs after implementing the changes:

| KPI                               | What we want           |
| --------------------------------- | ---------------------- |
| On-time delivery rate (≤10 min)   | Increase               |
| Average delivery time             | Decrease               |
| Andheri evening on-time rate      | Increase substantially |
| Koramangala evening on-time rate  | Increase substantially |
| Whitefield lunchtime on-time rate | Increase               |
| Fruits & Vegetables picking time  | Decrease               |

The first intervention should be tested through a randomised experiment across comparable evening shifts, comparing stores or shifts receiving additional capacity with a control group. Rider safety and workload should remain guardrails.

## **5. Final executive conclusion**

Blinkit's delivery problem in this project is not simply a Mumbai-versus-Bengaluru problem. It is a **cluster-and-time-specific operational problem**.

Mumbai's biggest weakness is Andheri during evenings, while Bengaluru struggles particularly in Koramangala evenings and Whitefield lunchtimes.

Operations should first address peak-hour capacity, then improve delivery-radius allocation, followed by fresh-produce picking efficiency.

The key lesson is that improving a city-wide average is not enough. Blinkit needs to identify exactly which stores, time periods and fulfilment processes are causing delays.

**Important project note:** These results are derived from our 9,060-row synthetic dataset, using the agreed `delivery_min <= 10` SLA definition. They must be presented as project findings, not actual Blinkit internal performance.

Pasted text.txt

Pasted text.txt

This gives us the core answer for Part D's insight assistant and executive memo.
