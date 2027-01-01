# Executive Memo

**To:** Regional Operations Director  
**From:** Blinkit Delivery SLA Analytics Project Team  
**Date:** 22 December 2026  
**Subject:** Improving the 10-minute delivery SLA in Mumbai and Bengaluru

## Problem

The analysis of 9,060 synthetic order records produced 8,734 cleaned records. Overall, 77.9025% of orders were delivered within 10 minutes. However, performance varies considerably across cluster and time combinations. Andheri–Evening recorded the weakest performance, with only 8.2627% of orders delivered within the SLA. Koramangala–Evening followed at 30.5785%, while Whitefield–Lunch achieved 51.4986%.

## Challenge

City-wide averages hide localised bottlenecks. The evening time band recorded only 54.2256% on-time delivery. Fruits & Vegetables recorded 62.8239%. Regression results also show positive associations between delivery time and distance (+2.0674), and evening peak conditions (+2.5454). However, these associations do not establish cause. The actual cause of these delays is unknown.

## Recommended resolution

Operations should prioritise three interventions:

1. Review delivery-radius allocation, which has the highest estimated saving of 9,028.5037 minutes.
2. Improve evening peak capacity, particularly around Andheri and Koramangala, with estimated savings of 7,017.7456 minutes.
3. Improve Fruits & Vegetables picking processes, with estimated savings of 2,960.5123 minutes.

These are model-based estimates, not guaranteed improvements. Begin with controlled pilots across comparable shifts and monitor on-time delivery, fulfilment time and rider workload.

## Caveat and ownership

The dataset is synthetic, so actual Blinkit performance and the real causes of delays remain unverified. If live operational data shows different bottlenecks or operational constraints, the recommended priorities may change.

**Owner:** Regional Operations Director, supported by cluster operations and fulfilment teams.  
**Decision requested:** Approve validation and controlled pilot planning.
