# AI Verification Log

## 1. Purpose

This log checks the claims made by the baseline and guided AI responses against the verified outputs of Parts A, B and C.

## 2. Verification of guided AI claims

| No. | AI claim | Verified project result | Source | Verdict |
|---|---|---|---|---|
| 1 | 9,060 raw records and 8,734 cleaned records | 9,060 raw rows and 8,734 clean rows | outputs/part_a_results.txt | Supported |
| 2 | Overall inclusive on-time rate is 77.90% | 77.9025% | outputs/part_a_results.txt | Supported |
| 3 | Andheri–Evening is the worst-performing cell at 8.2627% | Andheri–Evening, 8.2627% | outputs/part_b_results.txt | Supported |
| 4 | Evening is the lowest-performing time band at 54.2256% | 54.2256% | outputs/part_b_results.txt | Supported |
| 5 | Fruits & Vegetables is the lowest-performing category at 62.8239% | 62.8239% | outputs/part_b_results.txt | Supported |
| 6 | Rider availability per open order and evening peak have a correlation of -0.9607 | -0.9607 | outputs/part_c_results.txt | Supported |
| 7 | Final regression model R-squared is 0.6790 | 0.6790 | outputs/part_c_results.txt | Supported |
| 8 | Distance coefficient is +2.0674 and evening peak coefficient is +2.5454 | Both coefficients match | outputs/part_c_results.txt | Supported |
| 9 | Andheri mean residual is +0.9345 minutes | +0.9345 minutes | outputs/part_c_results.txt | Supported |
| 10 | Estimated savings are 9,028.5037, 7,017.7456 and 2,960.5123 minutes | All three values match the Part C results | outputs/part_c_results.txt | Supported |

## 3. Defects and limitations identified

### Defect 1: Unsupported city-level comparison in the baseline response

The baseline AI reported Mumbai and Bengaluru on-time rates of 78.02% and 77.79%, respectively. These figures were not supplied in the Grounding Pack. They should not be treated as verified until checked against the original project outputs.

### Defect 2: Causal interpretation in the baseline response

The baseline AI described falling rider availability and increasing store queues as explanations for evening delays. The correlation result of -0.9607 establishes an association, not proof of causation. These explanations require further operational evidence.

### Defect 3: External images in the guided response

The guided response included three external image links. The Agent Spec stated that no external tools were available and that the assistant should use only the supplied project knowledge. These images were unnecessary and were not supported by the Grounding Pack.

## 4. Overall assessment

The guided response followed the Agent Spec more carefully than the baseline response. It avoided inventing the missing city-level comparison and clearly identified limitations in the supplied information.

The guided response correctly reproduced the major verified figures from Parts A, B and C. However, the external image links were unnecessary and should be excluded from the final project presentation.

## 5. Baseline versus guided comparison

The baseline response provided a more detailed city-level narrative but included figures and causal explanations that were not verified by the supplied Grounding Pack. The guided response was more cautious, followed the supplied evidence more closely and clearly identified missing information. Overall, the guided response was more reliable for evidence-based operational recommendations, although its unnecessary external image links were a deviation from the Agent Spec.
