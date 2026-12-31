from pathlib import Path

import pandas as pd

from src.validation.validate_tickets import (
    validate_schema,
    validate_record_volume,
    validate_records,
)


# Establish the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


# Define the authoritative source file
SOURCE_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "customer_support_tickets.csv"
)


# --------------------------------------------------
# Load source dataset
# --------------------------------------------------

raw_tickets = pd.read_csv(SOURCE_FILE)

print("\n--- Source Data Loaded ---")
print(f"Source records: {len(raw_tickets):,}")


# --------------------------------------------------
# Execute automated data quality checks
# --------------------------------------------------

validate_schema(raw_tickets)

validate_record_volume(
    raw_tickets,
    expected_count=20000
)

tickets, quarantined_tickets = validate_records(
    raw_tickets
)


# --------------------------------------------------
# Confirm usable records remain
# --------------------------------------------------

if tickets.empty:
    raise ValueError(
        "Ingestion failed: no valid records available."
    )

print("\n--- Data Quality Validation Complete ---")
print(f"Accepted records: {len(tickets):,}")
print(f"Quarantined records: {len(quarantined_tickets):,}")


# Display basic dataset information
print("Project 001 - Customer Support Analytics")
print("Data ingestion successful.")
print(f"Total Records: {len(tickets): ,}")
print(f"Total columns: {len(tickets.columns)}")


# Preview selected columns
print("\n--- Dataset Preview ---")

print(
    tickets[
        [
            "Ticket_ID",
            "Issue_Category",
            "Priority_Level",
            "Resolution_Time_Hours",
            "Satisfaction_Score"
        ]
    ].head(5)
)


# Inspect DataFrame structure
print("\n--- DataFrame Schema ---")

tickets.info()


# Identify missing values
print("\n--- Missing Value Analysis ---")

missing_values = tickets.isna().sum()

print(missing_values)



# Validate primary key uniqueness
print("\n--- Duplicate Analysis ---")

duplicate_ids = tickets.duplicated(subset=["Ticket_ID"]).sum()

print(f"Duplicate Ticket IDs: {duplicate_ids: ,}")


# Check for fully duplicated records
duplicate_rows = tickets.duplicated().sum()

print(f"Duplicate Rows: {duplicate_rows: ,}")


# Generate descriptive statistics
print("\n--- Descriptive Statistics ---")

print(tickets[
        [
            "Resolution_Time_Hours",
            "Satisfaction_Score"
        ]
    ].describe()
)


# Analyze ticket resolution percentiles
print("\n--- Resolution Time Percentiles ---")

resolution_percentiles = tickets["Resolution_Time_Hours"].quantile([0.25, 0.5, 0.75, .90, .95, .99])

print(resolution_percentiles)

# Calculate resolution time skewness
print("\n--- Resolution Time Skewness ---")

resolution_skewness = tickets["Resolution_Time_Hours"].skew()

print(f"Skewness: {resolution_skewness: .4f}")


# Evaluate a hypothetical 48-hour SLA
print("\n--- SLA Feasibility Analysis ---")

sla_target = 48

resolution_hours = tickets["Resolution_Time_Hours"].dropna()

total_tickets = len(resolution_hours)

if total_tickets == 0:
    raise ValueError("No valid resolution times available.")

sla_met = (resolution_hours <= sla_target).sum()

sla_breached = (resolution_hours > sla_target).sum()

sla_compliance = sla_met / total_tickets * 100

sla_breached_rate = sla_breached / total_tickets * 100

print(f"SLA Target: {sla_target} hours")

print(f"Tickets Evaluated: {total_tickets: ,}")

print(f"Tickets Within SLA: {sla_met: ,}")

print(f"Tickets Exceeding SLA: {sla_breached: ,}")

print(f"SLA Compliance: {sla_compliance: .2f}%")

print(f"SLA Breach Rate: {sla_breached_rate: .2f}%")


# Identify most frequent resolution times
print("\n--- Resolution Time Mode ---")

resolution_mode = tickets["Resolution_Time_Hours"].mode()

print(resolution_mode)


# Analyze the relationship between resolution time and customer satisfaction
print("\n--- Correlation Analysis---")

pearson_correlation = tickets["Resolution_Time_Hours"].corr(tickets["Satisfaction_Score"], method="pearson")

print(f"Pearson Correlation: {pearson_correlation: .4f}")


# Investigate maximum resolution time
print("\n--- Resolution Time Frequency ---")

resolution_frequency = tickets["Resolution_Time_Hours"].value_counts()

print(resolution_frequency.head(10))


# Calculate concentration at maximum value
maximum_hours = resolution_hours.max()

maximum_count = (resolution_hours == maximum_hours).sum()

maximum_percentage = (maximum_count / total_tickets * 100)

print("\n--- Max Resolution Analysis ---")

print(f"Maximum Hours: {maximum_hours}")

print(f"Ticket Count: {maximum_count: ,}")

print(f"Percentage: {maximum_percentage: .2f}%")


# Investigate potential upper-bound censoring
print("\n--- Upper-Bound Censoring ---")

upper_boundary = (resolution_hours.value_counts().reindex(range(110,121), fill_value=0).sort_index())

print(upper_boundary)


# Analyze maximum resolution time category
print("\n--- Max Resolution by Category ---")

maximum_analysis = (
    tickets.assign(
        At_Maximum=(
            tickets["Resolution_Time_Hours"] == maximum_hours
        )
    )
    .groupby("Issue_Category")
    .agg(
        Total_Tickets=("Ticket_ID", "size"),
        Maximum_Tickets=("At_Maximum", "sum")
    )
)


maximum_analysis["Maximum_Pct"] = (
    maximum_analysis["Maximum_Tickets"] / maximum_analysis["Total_Tickets"] * 100
).round(2)

print(
    maximum_analysis.sort_values(
        "Maximum_Pct",
        ascending=False
    )
)

# Compare customer satisfaction by resolution group

print("\n--- Resolution Group Analysis ---")

# Classify resolution times relative to
# the historical 120-hour boundary

resolution_analysis = tickets.assign(
    Resolution_Group=(
        tickets["Resolution_Time_Hours"].map(
            lambda hours: (
                "Below 120 Hours" if hours < 120
                else "120 Hours" if hours == 120
                else "Above 120 Hours"
            )
        )
    ),
    Dissatisfied=(
        tickets["Satisfaction_Score"] <= 2
    )
)

resolution_summary = (
    resolution_analysis
    .groupby("Resolution_Group")
    .agg(
        Total_Tickets=("Ticket_ID", "size"),
        Average_Satisfaction=("Satisfaction_Score", "mean"),
        Dissatisfied_Tickets=("Dissatisfied", "sum")
    )
)

resolution_summary["Dissatisfaction_Pct"] = (
    resolution_summary["Dissatisfied_Tickets"]
    / resolution_summary["Total_Tickets"]
    * 100
)

print(resolution_summary.round(2).to_string())


# Compare satisfaction within each issue category

print("\n--- Category Resolution Analysis ---")

category_resolution = (
    resolution_analysis
    .groupby(
        ["Issue_Category", "Resolution_Group"]
    )
    .agg(
        Total_Tickets=("Ticket_ID", "size"),
        Average_Satisfaction=("Satisfaction_Score", "mean"),
        Dissatisfaction_Rate=("Dissatisfied", "mean")
    )
)

category_resolution["Dissatisfaction_Rate"] *= 100

print(category_resolution.round(2).to_string())