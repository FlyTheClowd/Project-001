"""
Project 001 - Enterprise Customer Support Analytics

Data validation module.

Validates incoming customer support data against
established schema and business requirements.
"""

import pandas as pd


# Expected source schema
REQUIRED_COLUMNS = {
    "Ticket_ID",
    "Customer_Name",
    "Customer_Email",
    "Ticket_Subject",
    "Ticket_Description",
    "Issue_Category",
    "Priority_Level",
    "Ticket_Channel",
    "Submission_Date",
    "Resolution_Time_Hours",
    "Assigned_Agent",
    "Satisfaction_Score",
}


# Known issue categories
KNOWN_CATEGORIES = {
    "Billing",
    "Fraud",
    "Account",
    "General Inquiry",
    "Technical",
}


# Established business rules
MIN_SATISFACTION = 1
MAX_SATISFACTION = 5
MIN_RESOLUTION_HOURS = 0


# Historical observation, used for warnings
HISTORICAL_MAX_HOURS = 120

def validate_schema(df: pd.DataFrame) -> None:
    """
    Validate the expected source schema.

    Raise an exception if required columns are missing or the dataset is empty.
    """

    if df.empty:
        raise ValueError(
            "Validation failed: dataset is empty."
        )

    missing_columns = REQUIRED_COLUMNS - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: "
            f"{sorted(missing_columns)}"
        )

    unexpected_columns = set(df.columns) - REQUIRED_COLUMNS

    if unexpected_columns:
        print(
            f"WARNING: Unexpected columns detected: "
            f"{sorted(unexpected_columns)}"
        )

    print("Schema validation passed.")


def validate_record_volume(
    df: pd.DataFrame,
    expected_count: int,
    warning_threshold: float = 0.10,
    rejection_threshold: float = 0.25
) -> None:
    "Validate incoming record volume against an established baseline."

    if expected_count <= 0:
        raise ValueError(
            "Expected count must be greater than zero."
        )

    if not 0 < warning_threshold < rejection_threshold <= 1:
        raise ValueError(
            "Invalid volume validation thresholds."
        )

    actual_count = len(df)

    deviation = (
        abs(actual_count - expected_count)
        / expected_count
    )

    print("\n--- Record Volume Validation ---")

    print(f"Expected Records: {expected_count:,}")
    print(f"Actual Records: {actual_count:,}")
    print(f"Deviation: {deviation:.2%}")

    if deviation >= rejection_threshold:
        raise ValueError(
            "Record volume exceeds acceptable deviation."
        )

    elif deviation >= warning_threshold:
        print(
            "WARNING: Unusual record volume detected."
        )

    else:
        print("Record volume validation passed.")


def validate_records(
    df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Validate individual customer support records.

    Return accepted and quarantined records.
    """

    print("\n--- Individual Record Validation ---")

    working_df = df.copy()

    original_count = len(working_df)

    # Identify and remove exact duplicates
    exact_duplicates = working_df.duplicated().sum()

    working_df = working_df.drop_duplicates().copy()

    print(f"Exact duplicates removed: {exact_duplicates:,}")

    # Normalize ticket identifiers
    ticket_ids = (
        working_df["Ticket_ID"]
        .astype("string")
        .str.strip()
    )

    # Identify missing ticket IDs
    missing_ids = (
        ticket_ids.isna()
        | ticket_ids.eq("")
    )

    # Identify conflicting duplicate ticket IDs
    conflicting_ids = (
        ticket_ids.duplicated(keep=False)
        & ~missing_ids
    )

    # Convert numeric fields for validation
    satisfaction = pd.to_numeric(
        working_df["Satisfaction_Score"],
        errors="coerce"
    )

    resolution = pd.to_numeric(
        working_df["Resolution_Time_Hours"],
        errors="coerce"
    )

    # Validate satisfaction scores
    invalid_satisfaction = ~(
        satisfaction.between(
            MIN_SATISFACTION,
            MAX_SATISFACTION
        )
        & satisfaction.mod(1).eq(0)
    ).fillna(False)

    # Validate resolution times
    invalid_resolution = ~(
        resolution.ge(MIN_RESOLUTION_HOURS)
        & resolution.lt(float("inf"))
    ).fillna(False)

    # Combine quarantine conditions
    quarantine_mask = (
        missing_ids
        | conflicting_ids
        | invalid_satisfaction
        | invalid_resolution
    )

    # Separate accepted and quarantined records
    accepted = working_df.loc[~quarantine_mask].copy()

    accepted["Resolution_Time_Hours"] = resolution.loc[accepted.index]

    accepted["Satisfaction_Score"] = satisfaction.loc[accepted.index]

    quarantined = working_df.loc[quarantine_mask].copy()

    # Evaluate warning conditions
    emails = accepted["Customer_Email"].astype("string")

    missing_emails = (
        emails.isna()
        | emails.str.strip().eq("")
    ).sum()

    unknown_categories = (
        ~accepted["Issue_Category"].isin(KNOWN_CATEGORIES)
    ).sum()

    extended_resolution = (
        resolution.loc[accepted.index]
        > HISTORICAL_MAX_HOURS
    ).sum()

    # Display validation results
    print(f"Original records: {original_count:,}")
    print(f"Missing ticket IDs: {missing_ids.sum():,}")
    print(f"Conflicting IDs: {conflicting_ids.sum():,}")
    print(f"Invalid satisfaction: {invalid_satisfaction.sum():,}")
    print(f"Invalid resolution: {invalid_resolution.sum():,}")

    print(f"WARNING - Missing emails: {missing_emails:,}")
    print(f"WARNING - Unknown categories: {unknown_categories:,}")
    print(f"WARNING - Extended resolution: {extended_resolution:,}")

    print(f"Accepted records: {len(accepted):,}")
    print(f"Quarantined records: {len(quarantined):,}")

        # Reconcile incoming and processed records

    accounted_records = (
        len(accepted)
        + len(quarantined)
        + exact_duplicates
    )

    reconciliation_difference = (
        original_count - accounted_records
    )

    print("\n--- Record Reconciliation ---")

    print(f"Incoming records: {original_count:,}")
    print(f"Accepted records: {len(accepted):,}")
    print(f"Quarantined records: {len(quarantined):,}")
    print(f"Duplicates removed: {exact_duplicates:,}")
    print(f"Accounted records: {accounted_records:,}")
    print(f"Difference: {reconciliation_difference:,}")

    if reconciliation_difference != 0:
        raise ValueError(
            "Record reconciliation failed. "
            f"Difference: {reconciliation_difference:,}"
        )

    print("Record reconciliation passed.")
    return accepted, quarantined