# Data Profiling and Preliminary Business Analysis

## 1. Executive Summary

An exploratory analysis was conducted on 20,000 synthetic
customer support tickets to evaluate data quality,
operational performance and customer satisfaction.

The investigation identified billing and fraud-related
interactions as the primary areas warranting further
business investigation.

These categories account for approximately 30% of ticket
volume and 63% of dissatisfied interactions.

The findings support a targeted operational review
before considering additional staffing expenditures.

## 2. Analysis Objectives

- Establish source data integrity.
- Identify duplicate records and missing values.
- Evaluate source field lengths.
- Assess customer satisfaction.
- Investigate operational performance.
- Explore potential drivers of dissatisfaction.
- Establish requirements for downstream data modeling.

## 3. Dataset Overview

| Attribute | Value |
|---|---|
| Source | Kaggle |
| Authoritative File | customer_support_tickets.csv |
| Total Records | 20,000 |
| Total Columns | 12 |
| Unique Ticket IDs | 20,000 |
| Issue Categories | 5 |
| Priority Levels | 4 |
| Communication Channels | 3 |
| Assigned Agents | 5 |
| Data Classification | Synthetic |

## 4. Data Quality Assessment

### 4.1 Source Integrity

| Validation | Result | Status |
|---|---:|---|
| Total Records | 20,000 | Pass |
| Unique Ticket IDs | 20,000 | Pass |
| Duplicate Ticket IDs | 0 | Pass |
| Missing Ticket IDs | 0 | Pass |
| Blank or Whitespace Fields | 0 | Pass |
| Field Completeness | 100% | Pass |

### 4.2 Duplicate File Detection

Two source CSV files were identified during acquisition.

SHA-256 validation established that both files contained
identical contents.

One file was designated as the authoritative source,
preventing the ingestion of 20,000 duplicate records.

### 4.3 Field Length Profiling

Measurements represent UTF-8 byte lengths of parsed
source values.

| Column | Minimum | Maximum | Average |
|---|---:|---:|---:|
| Ticket_ID | 10 | 10 | 10.00 |
| Customer_Name | 5 | 26 | 13.31 |
| Customer_Email | 15 | 36 | 22.74 |
| Ticket_Subject | 14 | 37 | 23.26 |
| Ticket_Description | 60 | 153 | 99.62 |
| Issue_Category | 5 | 15 | 9.06 |
| Priority_Level | 3 | 8 | 4.63 |
| Ticket_Channel | 4 | 8 | 5.66 |
| Submission_Date | 10 | 10 | 10.00 |
| Resolution_Time_Hours | 1 | 3 | 1.88 |
| Assigned_Agent | 9 | 15 | 11.19 |
| Satisfaction_Score | 1 | 1 | 1.00 |

All observed character field lengths are within the
proposed warehouse column capacities.

Additional capacity has been incorporated to accommodate
future source variability and international characters.

## 5. Operational Performance

### 5.1 Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Tickets | 20,000 |
| Average Resolution Hours | 39.23 |
| Minimum Resolution Hours | 1 |
| Maximum Resolution Hours | 120 |
| Average Satisfaction | 3.72 |
| Dissatisfied Tickets | 3,870 |
| Dissatisfaction Rate | 19.35% |

Dissatisfaction is defined as a customer satisfaction
score of 1 or 2 on a five-point scale.

### 5.2 Issue Category Analysis

| Category | Tickets | Dissatisfied | Dissatisfaction Rate |
|---|---:|---:|---:|
| Billing | 5,036 | 2,034 | 40.39% |
| Fraud | 1,040 | 413 | 39.71% |
| Account | 4,081 | 427 | 10.46% |
| General Inquiry | 3,925 | 403 | 10.27% |
| Technical | 5,918 | 593 | 10.02% |
| Total | 20,000 | 3,870 | 19.35% |

Billing and fraud account for 6,076 tickets and
2,447 dissatisfied interactions.

These categories represent 30.38% of total ticket
volume and 63.23% of dissatisfied interactions.

### 5.3 Resolution Performance by Category

| Category | Average Hours | Average Satisfaction |
|---|---:|---:|
| Billing | 42.94 | 2.98 |
| Fraud | 15.76 | 3.03 |
| Account | 42.60 | 4.05 |
| General Inquiry | 43.22 | 4.04 |
| Technical | 35.23 | 4.04 |

Fraud-related tickets demonstrated the shortest
average resolution duration while exhibiting the
second-highest dissatisfaction rate.

Billing and account-related tickets demonstrated
similar average resolution durations despite
substantially different satisfaction outcomes.

These observations warrant further investigation
into factors beyond resolution duration.

### 5.4 Priority Analysis

| Priority | Dissatisfaction Rate | Average Hours |
|---|---:|---:|
| Critical | 26.19% | 12.07 |
| High | 17.80% | 24.52 |
| Medium | 17.98% | 44.47 |
| Low | 20.23% | 46.17 |

Critical tickets received the fastest average
resolutions while exhibiting the highest
dissatisfaction rate among priority levels.

### 5.5 Communication Channel Analysis

| Channel | Dissatisfaction Rate | Average Hours |
|---|---:|---:|
| Email | 20.27% | 39.26 |
| Chat | 19.24% | 39.08 |
| Web Form | 18.54% | 39.35 |

Channel-level dissatisfaction rates exhibited
a range of 1.73 percentage points.

### 5.6 Agent Performance Analysis

Agent-level dissatisfaction rates ranged from
18.92% to 19.93%.

The observed spread of 1.01 percentage points
indicates relatively consistent aggregate outcomes
across the support team.

Individual performance conclusions require
additional consideration of workload complexity,
ticket assignment and operational conditions.

## 6. Business Hypothesis Assessment

The following hypotheses were evaluated through
descriptive segmentation.

| Hypothesis | Preliminary Assessment |
|---|---|
| Dissatisfaction is concentrated among specific agents | Limited evidence |
| Repeat contacts experience lower satisfaction | Limited preliminary evidence |
| Communication channel is a major differentiator | Limited evidence |
| Priority is associated with satisfaction | Further investigation warranted |
| Issue category is associated with satisfaction | Strong descriptive evidence |
| Additional staffing will improve satisfaction | Insufficient information |

### 6.1 Comparative Dissatisfaction Spread

| Dimension | Percentage Point Spread |
|---|---:|
| Assigned Agent | 1.01 |
| Communication Channel | 1.73 |
| Priority Level | 8.39 |
| Issue Category | 30.37 |

These measurements describe differences between
group-level rates. They do not independently
establish causation or statistical significance.

## 7. Business Recommendations

### 7.1 Billing Process Review

Investigate recurring billing disputes, payment
errors, communication practices and resolution
outcomes.

### 7.2 Fraud Resolution Review

Investigate customer expectations, escalation
procedures and communication throughout fraud
investigations.

### 7.3 Staffing Assessment

Evaluate workforce capacity using additional
operational information, including:

- Employee schedules
- Active handling duration
- Customer queue times
- Ticket arrival patterns
- Agent availability
- Escalation frequency

The existing dataset is insufficient to support
a definitive headcount recommendation.

## 8. Analytical Limitations

The dataset consists of synthetic records and
contains simulated business relationships.

Findings demonstrate analytical methodologies
and hypothetical business decision-making.

Observed relationships must not be interpreted
as verified outcomes from a real organization.

Additional limitations include:

- No complete ticket lifecycle history.
- No independently verified customer identifiers.
- No employee labor costs.
- No resolution outcome classifications.
- No contractual service-level targets.
- No direct customer retention measurements.

## 9. Recommended Next Steps

- Automate data quality validation using Python.
- Establish a reproducible ingestion pipeline.
- Implement Amazon S3 storage.
- Develop AWS Glue transformations.
- Create a dimensional warehouse in Amazon Redshift.
- Develop an interactive Power BI semantic model.
- Implement financial scenario analysis.

## 10. Advanced Resolution Time Analysis

### 10.1 Resolution Time and Customer Satisfaction

A Pearson correlation analysis identified a near-zero
linear relationship between resolution time and
customer satisfaction.

Additional segmentation was performed to investigate
whether tickets with extended resolution times
experienced materially different satisfaction outcomes.

| Resolution Group | Tickets | Avg. Satisfaction | Dissatisfaction |
|---|---:|---:|---:|
| Below 120 Hours | 18,666 | 3.73 | 19.25% |
| 120 Hours | 1,334 | 3.70 | 20.69% |

The observed difference in dissatisfaction was
1.44 percentage points.

These findings suggest that resolution duration alone
provides limited insight into customer dissatisfaction
within this synthetic dataset.

### 10.2 Potential Upper-Bound Censoring

An investigation into resolution time frequency
identified a concentration of records at 120 hours.

| Metric | Value |
|---|---:|
| Maximum Observed Resolution Time | 120 Hours |
| Records at Maximum | 1,334 |
| Percentage of Records | 6.67% |

The concentration suggests potential upper-bound
censoring or an artificial data generation constraint.

The originating logic has not been independently
verified.

### 10.3 Analytical Treatment

The following decisions were established:

- Retain all original source records.
- Preserve reported resolution times.
- Document potential upper-bound censoring.
- Monitor maximum-duration tickets separately.
- Display sample sizes alongside segmented metrics.
- Avoid imputing unsupported resolution durations.

### 10.4 Preliminary SLA Feasibility

A hypothetical 48-hour resolution threshold was
evaluated against a proposed 90% compliance objective.

| Metric | Value |
|---|---:|
| Evaluated Tickets | 20,000 |
| Compliant Tickets | 13,846 |
| Exceeding Threshold | 6,154 |
| Current Compliance | 69.23% |
| Target Compliance | 90.00% |
| Performance Gap | 20.77 pp |
| Additional Compliant Tickets Required | 4,154 |

The proposed threshold represents elapsed hours.
No contractual SLA is established by the source data.

### 10.5 Business Recommendations

- Investigate billing and fraud-related processes.
- Evaluate category-specific dissatisfaction drivers.
- Monitor resolution efficiency independently.
- Investigate potential resolution time censoring.
- Evaluate staffing requirements using workload,
  capacity and operational demand data.

The findings are exploratory and do not establish
causation.

## 11. Supporting Documentation

- [Data Source](data_source.md)
- [Data Dictionary](data_dictionary/data_dictionary.md)
- [Performance Analysis Script](../src/analysis/Get-TicketPerformance.ps1)

---

**Project:** Enterprise Customer Support Analytics
**Author:** Duane Smith
**Document Version:** 1.1
**Analysis Date:** December 28, 2026
**Documentation Date:** December 30, 2026