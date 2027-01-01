# Blinkit Delivery SLA Diagnostic

## Project Overview

This project analyses where Blinkit's 10-minute delivery promise is breaking across Mumbai and Bengaluru and identifies three operational improvements.

The analysis uses synthetic order-level data, not actual Blinkit operational records.

## Project Structure

- generate_data.py: Generates synthetic data.
- helpers.py: Shared helper functions.
- code/part_a.py: Data cleaning and KPI analysis.
- code/part_b.py: Bottleneck analysis and hypothesis testing.
- code/part_c.py: Correlation, regression and recommendations.
- outputs/: Results and CSV tables.
- docs/: Findings, KPI tree, data dictionary, chart specifications and executive memo.
- agent/: Agent specification, grounding pack, test runs and verification log.

## Setup

Install dependencies using:
pip install -r requirements.txt

## Running the Project

Run these commands from the repository root in this order:

python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py

The scripts regenerate the analysis outputs. The generated data/ folder is not included in the GitHub submission.

## Cleaning Method

The cleaning process follows the pinned sequence in Part A. Duplicate records are removed, invalid and missing values are identified, and valid medians are calculated before replacing missing or impossible delivery-time and distance values. Cluster and category labels are standardised.

## Key Findings

- Overall on-time delivery: 77.9025%.
- Andheri–Evening on-time delivery: 8.2627%.
- Evening-band on-time delivery: 54.2256%.
- Final regression model R-squared: 0.6790.

See the Part B and Part C findings documents for the complete analysis.

## AI Assistance Disclosure

AI assistance was used to help draft, debug and explain code and documentation. Project outputs were generated and checked using the project scripts. Part D contains the assistant specification, grounding pack, baseline and guided runs, and verification log.

## Important Limitation

The dataset is synthetic. Findings describe patterns in generated data and must not be interpreted as confirmed causes or actual Blinkit operational performance.
