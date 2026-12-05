# Data Validator: Deterministic Data Quality Checks

The Data Validator runs 8 deterministic check modules (34 checks) in seconds against the requirements of a [Bayesian Marketing Mix Model](../core-concepts/bayesian-modeling.md). It catches problems that would otherwise surface as poor model fit or unreliable results, including missing spend data for key weeks, multicollinearity between channels, plan spreading artifacts, and control anomalies.

> **Note**: The Data Validator is not automatic. You trigger it manually from the Model Warehouse by clicking **Run Data Validator** after uploading your CSV file.

---

## Triggering Validation

Upload your CSV file (Excel is not supported), then click **Run Data Validator** to run the check suite.

![Triggering the Data Validator](./images/dv-trigger.png)

| # | Element | Description |
|---|---------|-------------|
| 1 | **Data Source Configuration header** | Step 1 of the model creation wizard: upload your dataset here before any modeling |
| 2 | **CSV upload area** | Drag-and-drop or click to browse. Accepts CSV files only (.csv). Excel (.xlsx) is not supported. For subsequent model creation, keep the file within the 10 MB model-upload limit |
| 3 | **Run Data Validator button** | Starts the deterministic validation suite immediately. Disabled until a file is uploaded. The **Browse saved datasets** control also lets you pick an existing dataset |

Validation runs in-process on the worker and typically finishes in seconds, displaying ranked findings grouped by priority (**Must fix**, **Worth checking**, and **For your information**).

---

## Interpreting Results

When validation completes, a split-pane results modal displays all findings organized by severity.

![Validation results modal](./images/dv-results.png)

| # | Element | Description |
|---|---------|-------------|
| 1 | **Summary badges** | Top-level status: green "Valid Dataset" or red "Issues Found", plus counts for each severity level (Errors, Warnings, Info) |
| 2 | **Issues list (left pane)** | Scrollable list of all findings. Each issue shows a severity icon, message, affected columns (as code badges), and category tag. Click any issue to see details |
| 3 | **Issue detail (right pane)** | Selected issue expanded: severity-colored alert box, specific recommendation explaining **what** to fix and **why** it matters for MMM, plus category-level insights with key findings and action items |
| 4 | **Footer actions** | Close/Skip button (left) and Apply Transformations button (right, if the Data Transformer has suggestions to apply) |

### Severity Levels

| Level | Icon | Color | Meaning | Examples |
|---|---|---|---|---|
| **Error** | AlertCircle | Red | Critical --- prevents reliable model fitting | Missing date/KPI column, VIF > 10, duplicate columns, negative media spend |
| **Warning** | AlertCircle | Yellow | Quality impact --- model runs but accuracy suffers | High correlation (r > 0.9), plan spreading, sparse campaigns (>70% zeros), structural breaks |
| **Info** | Info | Blue | Informational --- good to know, no immediate action needed | Column inventory, data completeness %, hierarchy detection |

---

## The 8 Deterministic Check Modules (34 Checks)

The validator runs 8 deterministic Python check modules (34 total checks), each examining a specific aspect of data quality for MMM.

![Data validation check modules](./images/dv-categories.png)

| # | Check Module | What It Checks | Key Thresholds |
|---|----------|---------------|----------------|
| 1 | **Structure** | Date/KPI/media column detection, date parsing, duplicates, missing values, negative spend, zero-variance columns | Missing date or KPI = ERROR; blank cells or negative spend flagged |
| 2 | **Frequency** | Cadence detection (daily/weekly/monthly), date gaps, monthly plan spreading (even weekly splits from monthly budgets) | Plan spreading (CV < 0.01 in 4-week windows) = WARNING |
| 3 | **Alignment** | Spend/exposure pairing, misalignment (spend > 0 while exposure = 0), Spearman correlation, sparse campaigns | Misaligned periods = WARNING; correlation r < 0.3 = WARNING; > 70% zeros = WARNING |
| 4 | **Multiplier** | Revenue vs volume KPI detection, multiplier variance (CV), zero and negative values | CV > 0.5 = WARNING; zeros or negatives = ERROR |
| 5 | **Controls** | Price series (negatives, > 20% jumps), distribution bounds, promotion spikes | > 20% price jump = WARNING; negatives = ERROR |
| 6 | **Coverage** | Sample size, active media coverage percentage, hierarchy column coverage | < 52 rows = ERROR; < 104 rows = WARNING; < 20% media coverage = WARNING |
| 7 | **Outliers** | IQR-based spike detection (3x IQR bounds), structural breaks between data halves | > 5% outliers = ERROR; > 50% mean shift = WARNING |
| 8 | **Collinearity** | Correlation matrix (> 0.9 pairs), VIF calculation, identical/duplicate columns | VIF > 10 = ERROR; VIF 5-10 = WARNING; r > 0.9 = WARNING |

For detailed technical explanations of each category, see [Data Validation (Technical Reference)](../data/data-validation.md).

---

## Common Issues and How to Fix Them

| Issue | Impact on Model | How to Fix |
|---|---|---|
| **Missing date or KPI column** | Model cannot fit at all | Ensure your CSV has a date column and a target KPI column (e.g., revenue, sales, units) |
| **High multicollinearity** (VIF > 10) | Coefficient uncertainty inflated, individual channel effects unidentifiable | Remove one of the correlated variables, include lift tests or strengthen the prior assumptions |
| **Plan spreading** (even weekly splits) | [Adstock](../core-concepts/adstock-effects.md) and [saturation](../core-concepts/saturation-curves.md) estimates will be biased because there's no real weekly variation | Request actual weekly delivery data from your media agency instead of monthly plans divided by 4 |
| **Sparse campaigns** (> 70% zeros) | Unstable ROI estimates due to insufficient data points | Aggregate to a higher time granularity (monthly), or exclude the channel and add back later with more data |
| **Structural break in KPI** (> 50% shift) | Model may not generalize across the break | Investigate the cause (business event, data error). Consider modeling periods separately or adding a structural break event |
| **Negative media spend** | Violates the assumption that more spend = more outcome | Fix data errors. If these are refunds/credits, net them against positive spend periods |
| **Data leakage** (r > 0.95 same-period) | Model "learns" from the outcome, producing inflated and meaningless ROI | Verify the column isn't derived from the KPI. Remove or lag the variable appropriately |

---

## Data Transformer (Post-Validation)

After reviewing validation results, you can apply automated fixes using the Data Transformer. Click **Apply Transformations** in the results footer to choose a transformation mode:

| Mode | Time | Scope | Best For |
|---|---|---|---|
| **Fix Errors Only** | 2-4 min | ~5-10 transforms | Resolving validation errors and warnings identified by the validator |
| **Comprehensive** (default) | 4-6 min | ~15-30 transforms | Full cleanup: error fixes plus feature engineering, normalization, and model preparation |
| **Enhancements Only** | 3-5 min | ~10-20 transforms | Skip error fixes, apply only feature engineering and advanced transformations |

You can also provide **custom instructions** (e.g., "Create 7-day rolling average for revenue", "Apply log transformation to all spend columns"). After the transformer runs, you review and select which new columns to keep --- original columns are always preserved.

---

## Tips for Clean Validation Results

- **Use consistent date formats** across your file. Mixed formats are the most common cause of schema errors.
- **Include at least 104 weeks (2 years) of data** when possible. The validator flags < 52 weeks as an error and < 104 weeks as a warning because short time series reduce [seasonality](../core-concepts/seasonality.md) detection and model reliability.
- **Ensure spend variation per channel.** Channels with constant spend (zero variance) cannot be identified by any model --- the validator flags these as errors.
- **Pair spend with exposure metrics** (e.g., `tv_spend` with `tv_impressions`). The alignment validator checks for mismatched periods and low correlation between paired columns.
- **Break out platforms individually** (e.g., Facebook and Instagram as separate columns rather than combined "Social") for more granular attribution and to reduce multicollinearity.

---

## Re-Running the Validator

Validation results are displayed in the modal during your session and are not stored permanently. After making changes to your data:

1. Re-upload the corrected CSV file
2. Click **Run Data Validator** again
3. Confirm all previous errors and warnings are resolved

Iterate until you see the green **Valid Dataset** badge with zero errors.

---

## Next Steps

**Platform guides:**
- [Model Creation Wizard](./model-creation-wizard.md) --- Continue to model setup after validation
- [Model Configuration](./model-configuration.md) --- Configure [priors](../core-concepts/priors-and-distributions.md) and transforms
- [Measurement](./measurement.md) --- Interpreting model results

**Core concepts:**
- [Bayesian Modeling](../core-concepts/bayesian-modeling.md) --- Why Bayesian models need clean data
- [Priors & Distributions](../core-concepts/priors-and-distributions.md) --- How validation informs prior choices
- [Saturation Curves](../core-concepts/saturation-curves.md) --- Why spend/exposure alignment matters
- [Adstock Effects](../core-concepts/adstock-effects.md) --- Why plan spreading distorts carryover estimates

**Data reference:**
- [Data Validation (Technical)](../data/data-validation.md) --- Deep dive on each validation category
- [Data Requirements](../data/data-requirements.md) --- What data you need
- [Data Preparation](../data/data-preparation.md) --- Cleaning and formatting best practices
