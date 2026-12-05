# Data Validation — How the Data Validator Checks Your Data

The platform includes a deterministic Data Validator that checks your uploaded dataset against the requirements of a Bayesian Marketing Mix Model. It catches problems that would otherwise surface as poor model fit or unreliable results.

## Why Data Validation Matters

The principle is simple: **garbage in, garbage out**. If your data contains errors, gaps, or inconsistencies, no statistical model — however sophisticated — can produce reliable insights. The Data Validator acts as a quality gate between your raw data and your model.

## How the Data Validator Works

The Data Validator is not automatic. After uploading your data in the Warehouse configuration screen, click **Run Data Validator** to run 8 deterministic check modules (34 checks) in seconds.

## What It Checks

The validator runs 8 deterministic check modules (34 checks total) across your dataset:

### 1. Structure

Checks that your data structure is valid:

- Date, KPI (revenue/sales), and media columns detected and parsed cleanly
- No duplicate rows, blank cells, negative media spend, or zero-variance columns
- Consistent headers and data types across columns

### 2. Frequency

Analyzes time series cadence:

- Confirms consistent daily, weekly, or monthly intervals
- Detects plan-spreading patterns (for example, even weekly splits of monthly budgets)
- Identifies gaps in the date sequence

### 3. Alignment

Checks that spend and exposure variables align:

- Spend and exposure pairing across channels
- Detects misaligned periods (spend > 0 while exposure = 0) and low Spearman correlation
- Flags sparse campaigns with high shares of zero periods

### 4. Multiplier

Validates multiplier columns for revenue vs volume KPIs:

- Detects revenue vs volume KPI structure
- Checks multiplier variance (CV) and flags zero or negative values

### 5. Controls

Reviews control variables:

- Price series checks (negatives and > 20% period-to-period jumps)
- Distribution bounds and promotion spikes

### 6. Coverage

Identifies sample size and activity gaps:

- Overall history length (< 52 rows error, < 104 rows warning)
- Active media coverage percentage across channels
- Hierarchy column coverage for multi-region or multi-brand files

### 7. Outliers

Flags statistical outliers and regime shifts:

- IQR-based spike detection (3x interquartile range bounds) on numeric columns
- Structural breaks between halves of the dataset (> 50% mean shift)

### 8. Collinearity

Analyzes correlation and redundancy between variables:

- Variance Inflation Factor (VIF) analysis (VIF 5-10 warning, VIF > 10 error)
- Pairwise correlation detection (r > 0.9) and identical or duplicate columns
- Flags channels that move together so closely that the model cannot separate their effects

## Interpreting Results

The results modal displays findings in three severity levels:

| Severity | Meaning |
|----------|---------|
| **Errors** | Critical issues that should be resolved before modeling — e.g., missing KPI column, severe multicollinearity, data leakage |
| **Warnings** | Issues worth investigating — e.g., high outlier count, moderate channel correlation |
| **Info** | Observations and recommendations for improvement — e.g., naming suggestions, coverage notes |

Each issue includes:

- A description of the problem
- The affected columns and rows
- A specific recommendation for how to fix it
- The validation category it belongs to

When category-level insights are available, the modal also shows summary findings and action items grouped by validation category.

## Common Issues and Fixes

| Issue | Impact | Fix |
|-------|--------|-----|
| Missing KPI column | Blocking — model cannot fit without a target | Add a revenue or sales column |
| High VIF between channels | High — model cannot distinguish channel effects | Consider combining correlated channels or removing one |
| Plan-spreading pattern | Moderate — inflates contribution estimates | Use actual weekly spend data instead of evenly split monthly budgets |
| Missing values in media spend | Moderate — gaps reduce model accuracy | Fill with 0 if no spend occurred, or source the missing data |
| Outlier in revenue | Moderate — can skew model coefficients | Verify if real (e.g., Black Friday) or a data error; consider adding event flags |
| Low variation in a channel | Low — model cannot estimate impact well | Consider combining with similar channels |

## Tips for Clean Validation Results

1. **Prepare data carefully** before upload — see [Data Preparation](data-preparation.md)
2. **Use zero instead of blank** for periods with no activity
3. **Include at least 52 weeks** of history for reliable seasonal patterns
4. **Separate channels** where possible rather than combining
5. **Check for multicollinearity** — if two channels always spend together, the model cannot distinguish their effects

## Re-Running the Validator

You can re-run the Data Validator at any time after making changes to your uploaded data by clicking **Run Data Validator** again. Validation results are displayed in the modal during your session and are not stored permanently.

→ **Next**: [Supported Channels](supported-channels.md) | [Data Requirements](data-requirements.md)

---

*See also: [Data Validator Guide](../platform-guide/data-auditor.md) | [Data Preparation](data-preparation.md)*
