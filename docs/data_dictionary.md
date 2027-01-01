# Data Dictionary — Blinkit Orders

Source table: `orders_raw.csv`

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Unique identifier assigned to an order | Order ID | Order Management Team | Duplicate rows affected this field; 60 exact duplicate rows were removed. |
| orders_raw.csv | store_id | Identifier of the store fulfilling the order | Store ID | Store Operations Team | Store IDs may be treated as quantities instead of identifiers, producing misleading numerical analysis. |
| orders_raw.csv | city | City where the order was placed | Mumbai, Bengaluru | City Operations Team | City-level differences may be hidden if results are combined across both cities. |
| orders_raw.csv | category | Product category of the order | Product category | Category Operations Team | Inconsistent spellings produced 10 distinct raw spellings before standardisation. |
| orders_raw.csv | order_ts | Date and time when the order was placed | Timestamp | Order Management Team | Incorrect or inconsistent timestamps could place orders in the wrong date or time band. |
| orders_raw.csv | items | Number of items in the order | Item count | Inventory Operations Team | Larger orders may require more picking time, so item count can influence delivery time. |
| orders_raw.csv | distance_km | Distance travelled for the delivery | Kilometres | Delivery Operations Team | 42 impossible values above 10 km were found and replaced using the valid-value median. |
| orders_raw.csv | riders_per_open_order | Number of available riders relative to open orders | Riders per open order | Rider Operations Team | This ratio may change during the day and may not represent rider availability at the exact time of an order. |
| orders_raw.csv | delivery_min | Time taken to deliver an order | Minutes | Delivery Operations Team | 266 blank values and 23 impossible values above 90 minutes were found. Blank delivery times were dropped; impossible values were replaced using the valid-value median. |
| orders_raw.csv | cluster | Delivery area or locality assigned to an order | Six standardised clusters | City Operations Team | Inconsistent spellings produced 17 distinct raw spellings before standardisation. |