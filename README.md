# Credit Card Fraud Analytics | End-to-End Data Analytics & Machine Learning Project

**PostgreSQL · Python · Pandas · NumPy · Matplotlib · Seaborn · Power BI · Scikit-learn · SMOTE · XGBoost**

> **Portfolio case study:** Turning anonymized transaction records into fraud-risk insights, interactive reporting, and comparative machine learning evaluation.

## Project at a Glance

| Dataset | Fraud cases | Fraud prevalence | Deliverables |
|---|---:|---:|---|
| 284,807 transactions; 31 columns | 492 | 0.173% | SQL analysis, Python EDA, 2-page Power BI dashboard, 4-model comparison |

**What this project demonstrates:** SQL-based business analysis, data quality validation, statistical exploration, dashboard storytelling, imbalanced classification, leakage-aware preprocessing, and practical model evaluation.

## Business Problem

Fraudulent card transactions can create financial losses, customer friction, and investigation costs. The objective is to identify where labelled fraud is concentrated and assess whether predictive models could support a review-prioritization workflow. Because fraud represents only **0.173%** of the observations, accuracy alone is misleading: a model can be highly accurate while missing nearly all fraud.

### Key Questions

1. What share of transactions are fraudulent?
2. How does fraud incidence vary by transaction amount and elapsed time?
3. Which anonymized features differentiate fraud from legitimate activity?
4. How do Logistic Regression, Decision Tree, Random Forest, and XGBoost compare?
5. How should a business balance missed fraud against false alerts?

## Dataset

The project uses an anonymized credit-card transaction benchmark with:

| Field | Description |
|---|---|
| `Time` | Seconds elapsed since the first transaction; **not** clock time |
| `Amount` | Transaction value; currency is not established in the source report |
| `V1`–`V28` | Anonymized PCA-transformed numeric features |
| `Class` | Target label: `0` legitimate, `1` fraud |

- **Legitimate:** 284,315 (99.827%)
- **Fraudulent:** 492 (0.173%)

The data does not include customer identity, merchant, device, location, or actual timestamps. Consequently, the PCA features should not be assigned invented business meanings.

## End-to-End Workflow

1. **Data understanding and quality checks:** Inspect schema, nulls, duplicates, target balance, distributions, and invalid values.
2. **PostgreSQL analysis:** Calculate fraud KPIs and segment patterns by amount and elapsed-hour buckets.
3. **Python EDA:** Examine amount skew, outliers, class differences, feature distributions, correlations, and selected Mann–Whitney U comparisons.
4. **Power BI storytelling:** Build interactive **Fraud Overview** and **Fraud Pattern Analysis** pages.
5. **Predictive modelling:** Create a stratified 80/20 train-test split (`random_state=42`), fit scaling on training data, apply SMOTE to training data only, train four classifiers, and evaluate on the untouched test set.
6. **Business interpretation:** Compare detection coverage with false-alert burden and document validation gaps.

## SQL Analysis | PostgreSQL

The SQL work converts row-level transactions into investigation-friendly summaries:

- Overall transaction counts and fraud rate
- Fraud versus legitimate transaction value profiles
- Fraud counts and rates across amount bands (`<50`, `50–99`, `100–499`, `500–999`, `1000+`)
- Elapsed-hour analysis and hour-by-amount segments
- Feature-level class mean differences and correlations
- Fraudulent value concentration and high-value transaction review
- Final data-quality checks and KPI summaries

### Selected Findings

| Finding | Result | Interpretation |
|---|---:|---|
| Highest fraud rate among the five amount bands | **0.4048%** in `500–999` | Higher observed rate, not proof of causation |
| Fraud transactions below 50 | **305 of 492** (~61.99%) | Most fraud cases occur in this low-value band by count |
| Fraudulent value in `100–499` band | **21,913.81** dataset units | Largest share of fraudulent amount among the reported bands |
| Notable feature correlations with fraud | `V17`, `V14`, `V12`, `V10`, `V16` | Anonymized statistical signals, not interpretable business drivers |

**Analytical caution:** Small hour-by-amount segments can show unstable rates. Segment volume and out-of-sample validation matter before prioritizing operational alerts.

## Python Exploratory Data Analysis

**Libraries:** Pandas, NumPy, Matplotlib, Seaborn; statistical tests used for selected feature comparisons.

EDA activities included:

- Schema and descriptive-statistics review
- Missing-value and duplicate checks
- Amount distribution and IQR-based outlier exploration
- Fraud/legitimate class comparison
- Elapsed-hour segmentation derived from `Time`
- `V1`–`V28` distribution and correlation analysis
- Mann–Whitney U tests for selected non-normal comparisons

**Notable exploratory features:** `V14`, `V12`, `V10`, `V17`, and `V16`.

## Power BI Dashboard
Two interactive report pages translate the analysis into a business-readable experience:

### Page 1: Fraud Overview
- Total transactions, fraud transactions, fraud percentage, and transaction value KPIs
- Legitimate-versus-fraud comparison
- Amount-band transaction distribution and fraud rate
- Fraud activity by elapsed hour
- Slicers and concise business takeaways

### Page 2: Fraud Pattern Analysis
- Average anonymized feature values by class
- Fraud-versus-legitimate amount comparison
- Transaction amount versus elapsed-time patterns
- Interactive filtering by class, amount range, and time range


<!-- After adding screenshots to assets/, uncomment these lines:
![Fraud Overview dashboard](assets/fraud-overview.png)
![Fraud Pattern Analysis dashboard](assets/fraud-pattern-analysis.png)
-->

## Machine Learning Approach

Four supervised classifiers were evaluated:

| Model | Role |
|---|---|
| Logistic Regression | Interpretable linear baseline |
| Decision Tree | Nonlinear rule-based baseline |
| Random Forest | Bagged tree ensemble |
| XGBoost | Gradient-boosted tree ensemble |

**Leakage-aware setup:** Stratified 80/20 split; `Time` and `Amount` standardized using training-fitted parameters; **SMOTE applied to training data only**; all models evaluated on the same untouched test partition.

### Preliminary Model Comparison

The source report transcribes the following results from a terminal screenshot. **These are provisional, not a verified final benchmark:** the original output contained duplicate Recall/PR-AUC columns and `NaN` entries for two models. A clean rerun is needed before treating the table as final.

| Model | Accuracy | Precision | Recall* | F1 | PR-AUC* |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 97.4211% | 5.8027% | 5.8027% | 10.9157% | 5.3431% |
| Decision Tree | 97.4281% | 5.2976% | 5.2976% | 9.9570% | 4.4085% |
| Random Forest | 99.8455% | 53.1646% | 85.7143% | 65.6250% | 83.2886% |
| XGBoost | 99.5400% | 25.5952% | 87.7551% | 39.6313% | 84.2287% |

*The Random Forest and XGBoost Recall/PR-AUC values were taken from later appended columns in the reported output. The original columns displayed `NaN`. Some other transcribed metric combinations also warrant checking against saved predictions and confusion matrices.*

### What the Preliminary Results Suggest

- **XGBoost** shows the highest reported Recall (~87.76%) and PR-AUC (~84.23%), favoring broader fraud detection.
- **Random Forest** shows the highest reported Precision (~53.16%) and F1 (~65.63%), favoring more actionable alerts at the tested threshold.
- Neither should be selected for production from this benchmark alone. The appropriate threshold depends on investigation capacity, false-positive costs, and missed-fraud costs.

**Metrics that matter:** Precision, Recall, F1, average precision/PR-AUC, and confusion-matrix counts. Accuracy is secondary in this heavily imbalanced dataset.

## Business Recommendations

1. **Prioritize human review** using model scores rather than automatically declining transactions from benchmark predictions.
2. **Tune alert thresholds** using investigation capacity, customer friction, and the relative cost of missed fraud.
3. **Monitor both false positives and false negatives**, alongside precision, recall, calibration, and drift.
4. **Validate chronologically and on representative new data** before operational deployment.
5. **Treat anonymized feature importance as predictive association**, not a causal explanation.

## Reproducibility and Project Files

Suggested repository layout (adapt paths to the files actually committed):

text
credit-card-fraud-analytics/
├── README.md
├── sql/                 # PostgreSQL queries
├── notebooks/           # EDA and modelling notebooks
├── powerbi/             # PBIX or PBIT report
├── assets/              # Dashboard screenshots and charts
├── reports/             # Sanitized project report
└── requirements.txt     # Python dependencies, when available
```

**To reproduce:** Obtain the authorized dataset, run the SQL scripts against a local PostgreSQL table, run the EDA and modelling notebooks with pinned dependencies, and connect the Power BI report to the appropriate local data source. The reference report does **not** specify exact file paths, package versions, table DDL, or executable commands; add these from the actual repository rather than assuming they exist.

## Limitations and Next Improvements

- Public benchmark data may not represent current fraud patterns or real-world fraud prevalence.
- No actual timestamps, merchant, customer, location, or device fields are available.
- The random stratified split does not measure future-period generalization.
- The model comparison requires a **clean rerun** with one column per metric and saved confusion matrices.
- Further work: threshold tuning, calibration, chronological validation, cross-validation, and exporting exact feature-importance values.

## Project Takeaway

This project demonstrates an end-to-end fraud analytics workflow: **SQL investigation → Python EDA → Power BI communication → imbalanced machine learning evaluation → risk-aware business recommendations**. Its value lies not only in model scores but also in translating highly imbalanced transaction data into defensible analysis and decision-support insights.

---

**Author:** Raghuvendra Shrivastav  
**Focus:** Data Analytics · Business Intelligence · Fraud Analytics · Machine Learning  
**Reference:** *Credit Card Analysis Report.docx* (project analysis report supplied by the author).
