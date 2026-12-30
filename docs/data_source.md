# Data Source Documentation

## 1. Overview

Project 001 utilizes a synthetic customer support dataset
to demonstrate an end-to-end data engineering and business
intelligence solution.

The dataset represents customer interactions across
multiple support channels, issue categories, priority
levels and support agents.

## 2. Source Information

| Attribute | Description |
|---|---|
| Dataset | Customer Support Tickets - CRM Dataset |
| Publisher | AJverse |
| Platform | Kaggle |
| Data Classification | Synthetic |
| Source Format | CSV |
| License Listed | MIT |
| Acquisition Date | 2026-12-28 |
| Acquisition Method | Kaggle CLI |
| Refresh Frequency | Unspecified |

### Source URL

[Customer Support Tickets - CRM Dataset](https://www.kaggle.com/datasets/ajverse/customer-support-tickets-crm-dataset)

## 3. Business Purpose

The dataset supports the analysis of customer service
operations and provides a foundation for investigating
operational performance, customer satisfaction and
potential process improvements.

Primary business objectives include:

- Evaluate customer support demand.
- Identify drivers of customer dissatisfaction.
- Analyze resolution times across business dimensions.
- Compare support channel performance.
- Evaluate ticket priority and issue complexity.
- Support operational decision-making.

## 4. Source File Inventory

| Filename | Records | Columns | Status |
|---|---:|---:|---|
| customer_support_tickets.csv | 20,000 | 12 | Authoritative |
| enhanced_customer_support_data.csv | 20,000 | 12 | Excluded |

## 5. Data Acquisition

The dataset can be acquired using the Kaggle CLI
after configuring the required authentication.

Run the following command from the repository root:

```bash
kaggle datasets download -d ajverse/customer-support-tickets-crm-dataset -p data/raw --unzip
```

The original source files are stored locally within
the following directory:

```text
data/raw/
```

Raw datasets are excluded from Git version control
through the repository's .gitignore configuration.

## 6. Duplicate Source File Investigation

During initial data profiling, two source files
were identified with identical file sizes, record
counts and column structures.

SHA-256 file hashes were generated and compared
to establish whether the files contained identical
data.

### Validation Results

| Validation | Result |
|---|---|
| Record count comparison | Identical |
| Column count comparison | Identical |
| Column name comparison | Identical |
| SHA-256 comparison | Identical |

### Engineering Decision

The customer_support_tickets.csv file was designated
as the authoritative ingestion source.

The enhanced_customer_support_data.csv file was
excluded from subsequent ingestion to prevent
duplicate records and inflated business metrics.

Both original files are retained locally for
traceability.

### Business Impact

Ingesting both files without validation would have
increased reported ticket volume from 20,000 to
40,000 records, resulting in a 100% overstatement
of support demand when counting rows.

## 7. Data Granularity

Each source record represents one customer support
ticket.

| Attribute | Value |
|---|---|
| Grain | One record per support ticket |
| Candidate Primary Key | Ticket_ID |
| Source Records | 20,000 |
| Distinct Ticket IDs | 20,000 |
| Missing Ticket IDs | 0 |
| Duplicate Ticket IDs | 0 |

## 8. Data Limitations

The dataset is synthetic and does not represent
actual commercial customer interactions.

The following limitations apply:

- No active agent handling time.
- No employee staffing schedules.
- No explicit first response timestamps.
- No contractual SLA thresholds.
- No financial cost per ticket.
- No complete ticket status history.
- No independently verified customer identifiers.

These limitations restrict the ability to establish
staffing requirements, historical backlog, contractual
SLA compliance and actual financial impact.

Any financial scenarios introduced into the project
will be documented separately as hypothetical
business assumptions.

## 9. Data Governance

The following controls apply to source data:

- Preserve original source files without modification.
- Exclude raw and processed datasets from Git.
- Exclude authentication credentials from Git.
- Perform source validation before ingestion.
- Document transformation logic.
- Avoid publishing unnecessary customer-level details.
- Maintain source attribution.

## 10. Related Documentation

- [Data Dictionary](data_dictionary/data_dictionary.md)
- [Data Profiling Report](data_profiling.md)

---

**Project:** Enterprise Customer Support Analytics  
**Author:** Duane Smith  
**Document Version:** 1.0  
**Last Updated:** December 29, 2026