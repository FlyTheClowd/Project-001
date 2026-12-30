# Data Dictionary

## 1. Overview

This document defines the source data elements, business
definitions, proposed data types, validation requirements
and analytical applications associated with Project 001.

Data type recommendations are preliminary and will be
validated prior to Amazon Redshift implementation.

## 2. Dataset Metadata

| Attribute | Value |
|---|---|
| Dataset | Customer Support Tickets |
| Source File | customer_support_tickets.csv |
| Source Format | CSV |
| Record Count | 20,000 |
| Column Count | 12 |
| Grain | One record per support ticket |
| Candidate Primary Key | Ticket_ID |
| Data Classification | Synthetic |
| Target Warehouse | Amazon Redshift |

## 3. Source Schema

All source fields are initially ingested as text.
The target data types below represent proposed
warehouse mappings.

| Source Column | Proposed Target Type | Required | Classification |
|---|---|---|---|
| Ticket_ID | VARCHAR(50) | Yes | Identifier |
| Customer_Name | VARCHAR(255) | Yes | PII-like |
| Customer_Email | VARCHAR(320) | Yes | PII-like |
| Ticket_Subject | VARCHAR(500) | Yes | Unstructured |
| Ticket_Description | VARCHAR(65535) | Yes | Unstructured |
| Issue_Category | VARCHAR(100) | Yes | Categorical |
| Priority_Level | VARCHAR(25) | Yes | Categorical |
| Ticket_Channel | VARCHAR(50) | Yes | Categorical |
| Submission_Date | DATE | Yes | Temporal |
| Resolution_Time_Hours | DECIMAL(10,2) | Yes | Numerical |
| Assigned_Agent | VARCHAR(255) | Yes | PII-like |
| Satisfaction_Score | SMALLINT | Yes | Ordinal |

Required fields reflect the proposed data contract
for the current synthetic dataset.

## 4. Field Definitions

### 4.1 Ticket_ID

**Business Definition**

Unique identifier assigned to an individual customer
support ticket.

**Validation Rules**

- Must contain a value.
- Must be unique within the dataset.
- Must preserve the original identifier format.

**Analytical Applications**

- Ticket volume
- Duplicate detection
- Record-level reconciliation
- Ticket-level drill-through

### 4.2 Customer_Name

**Business Definition**

Name associated with the customer submitting the
support request.

**Validation Rules**

- Must contain a value.
- Remove unintended leading and trailing whitespace
  during transformation.

**Analytical Applications**

- Customer identification
- Customer-level investigation

Customer names must not independently serve as
unique customer identifiers.

### 4.3 Customer_Email

**Business Definition**

Email address associated with the customer submitting
the support request.

**Validation Rules**

- Must contain a value.
- Must satisfy the defined email format requirements.
- Preserve the original value in the raw layer.
- Evaluate normalization rules before customer matching.

**Analytical Applications**

- Repeat contact analysis
- Customer segmentation
- Email domain analysis

An email address is a candidate customer identifier
and does not guarantee a unique individual.

### 4.4 Ticket_Subject

**Business Definition**

Short textual summary describing the reported issue.

**Validation Rules**

- Must contain a value.
- Preserve meaningful punctuation and characters.

**Analytical Applications**

- Text classification
- Keyword analysis
- Recurring issue identification

### 4.5 Ticket_Description

**Business Definition**

Detailed customer-provided description of the
reported issue.

**Validation Rules**

- Must contain a value.
- Preserve original source text in the raw layer.
- Preserve supported special characters and line breaks.

**Analytical Applications**

- Sentiment analysis
- Natural language processing
- Root-cause investigation
- Automated ticket classification

### 4.6 Issue_Category

**Business Definition**

Business classification describing the primary
nature of the reported issue.

**Observed Values**

| Value | Definition |
|---|---|
| Technical | Product or technical support issues |
| Billing | Payment, invoicing or billing issues |
| Account | Account-related support requests |
| General Inquiry | General customer inquiries |
| Fraud | Suspected fraudulent activity |

**Validation Rules**

- Must contain a value.
- Flag previously unrecognized categories for review.

**Analytical Applications**

- Demand analysis
- Category-level satisfaction
- Process improvement
- Resource allocation

### 4.7 Priority_Level

**Business Definition**

Assigned urgency classification of a support ticket.

**Observed Values and Proposed Sort Order**

| Priority | Sort Order |
|---|---:|
| Critical | 1 |
| High | 2 |
| Medium | 3 |
| Low | 4 |

**Validation Rules**

- Must contain a value.
- Must match an approved priority classification.

**Analytical Applications**

- Ticket prioritization
- Resolution performance
- Operational risk assessment
- Service-level analysis when targets are available

### 4.8 Ticket_Channel

**Business Definition**

Communication channel through which the customer
submitted the support request.

**Observed Values**

- Email
- Chat
- Web Form

**Validation Rules**

- Must contain a value.
- Flag previously unrecognized communication channels.

**Analytical Applications**

- Channel demand
- Channel effectiveness
- Customer experience
- Resource allocation

### 4.9 Submission_Date

**Business Definition**

Calendar date on which the support ticket was submitted.

**Source Format**

YYYY-MM-DD

**Validation Rules**

- Must contain a value.
- Must represent a valid calendar date.
- Flag dates occurring after the ingestion date.

**Analytical Applications**

- Time intelligence
- Seasonal demand analysis
- Monthly ticket trends
- Year-over-year comparisons

### 4.10 Resolution_Time_Hours

**Business Definition**

Reported duration required to resolve a support ticket,
expressed in hours.

**Observed Statistics**

| Metric | Value |
|---|---:|
| Minimum | 1 hour |
| Maximum | 120 hours |
| Average | 39.23 hours |

**Validation Rules**

- Must contain a numeric value.
- Must be greater than or equal to zero.
- Flag unusual values for investigation.

Observed minimum and maximum values are descriptive
statistics and do not establish permanent business limits.

**Analytical Applications**

- Average resolution time
- Median resolution time
- Resolution time distribution
- Operational efficiency

Resolution duration must not be interpreted as
active employee labor hours.

### 4.11 Assigned_Agent

**Business Definition**

Support agent assigned to the customer support ticket.

**Validation Rules**

- Must contain a value.
- Standardize unintended whitespace.
- Evaluate identity consistency across records.

**Analytical Applications**

- Workload distribution
- Agent-level satisfaction
- Resolution performance
- Case-mix analysis

Agent names are descriptive attributes and should
not serve as permanent warehouse surrogate keys.

### 4.12 Satisfaction_Score

**Business Definition**

Numerical rating representing customer satisfaction
with the support interaction.

**Observed Scale and Proposed Interpretation**

| Score | Interpretation |
|---|---|
| 1 | Very Dissatisfied |
| 2 | Dissatisfied |
| 3 | Neutral |
| 4 | Satisfied |
| 5 | Very Satisfied |

**Validation Rules**

- Must contain an integer value.
- Must fall between 1 and 5 inclusive.

**Analytical Applications**

- Customer satisfaction rate
- Customer dissatisfaction rate
- Average satisfaction score
- Customer experience analysis

## 5. Proposed Dimensional Mapping

| Source Column | Proposed Destination |
|---|---|
| Ticket_ID | FactTickets |
| Customer_Name | DimCustomer |
| Customer_Email | DimCustomer |
| Ticket_Subject | TicketDetails |
| Ticket_Description | TicketDetails |
| Issue_Category | DimCategory |
| Priority_Level | DimPriority |
| Ticket_Channel | DimChannel |
| Submission_Date | DimDate |
| Resolution_Time_Hours | FactTickets |
| Assigned_Agent | DimAgent |
| Satisfaction_Score | FactTickets |

Dimension keys will reference the corresponding
dimension tables from the ticket fact table.

Final mappings remain subject to physical data
modeling and warehouse design decisions.

## 6. Derived Business Metrics

| Metric | Calculation |
|---|---|
| Ticket Volume | Distinct count of Ticket_ID |
| Average Resolution Time | Average of Resolution_Time_Hours |
| Average Satisfaction | Average of Satisfaction_Score |
| CSAT | Scores of 4 or 5 divided by valid ratings |
| Dissatisfaction Rate | Scores of 1 or 2 divided by valid ratings |
| Neutral Rate | Scores of 3 divided by valid ratings |
| Repeat Contact Emails | Count of emails associated with multiple tickets |

Percentage-based metrics are multiplied by 100
when presented as numeric percentages.

## 7. Data Classification and Governance

Although the source dataset is synthetic, the project
applies privacy-conscious handling practices.

Customer names, email addresses, agent names and
unstructured text are treated as potentially sensitive
data elements.

Public-facing reports should prioritize aggregated
business information and avoid unnecessary exposure
of individual records.

## 8. Related Documentation

- [Data Source Documentation](../data_source.md)
- [Data Profiling Report](../data_profiling.md)

---

**Project:** Enterprise Customer Support Analytics  
**Author:** Duane Smith  
**Document Version:** 1.0  
**Last Updated:** December 29, 2026