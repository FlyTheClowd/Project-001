import pandas as pd

from src.validation.validate_tickets import (
    validate_schema,
    validate_records
)

df = pd.read_csv("data/raw/customer_support_tickets.csv")

test_df = df.copy()


# Introduce intentional failures
test_df.loc[0, "Ticket_ID"] = None
test_df.loc[1, "Satisfaction_Score"] = 7
test_df.loc[2, "Resolution_Time_Hours"] = -10


# Introduce warning conditions
test_df.loc[3, "Customer_Email"] = None
test_df.loc[4, "Issue_Category"] = "Shipping"
test_df.loc[5, "Resolution_Time_Hours"] = 168


# Introduce an exact duplicate
test_df = pd.concat(
    [test_df, test_df.iloc[[6]]],
    ignore_index=True
)


# Confirms test modifications preserved the source schema
assert test_df.columns.equals(df.columns), ("Test data contains unexpected schema changes.")

validate_schema(test_df)

accepted, quarantined = validate_records(test_df)

assert len(accepted) == 19997

assert len(quarantined) == 3

print("\nAll record count tests passed.")


# --------------------------------------------------
# Test conflicting duplicate ticket identifiers
# --------------------------------------------------

print("\n--- Conflicting Duplicate Test ---")

conflict_df = df.copy()

# Copy an existing ticket
conflicting_record = conflict_df.iloc[[0]].copy()

# Change its resolution time while retaining its ID
conflicting_record["Resolution_Time_Hours"] = (
    conflicting_record["Resolution_Time_Hours"] + 1
)

# Append the conflicting record
conflict_df = pd.concat(
    [conflict_df, conflicting_record],
    ignore_index=True
)

# Execute validation
conflict_accepted, conflict_quarantined = (
    validate_records(conflict_df)
)

# Verify expected record counts
assert len(conflict_accepted) == 19999

assert len(conflict_quarantined) == 2

# Verify both conflicting records share the same ID
assert conflict_quarantined["Ticket_ID"].nunique() == 1

# Verify the correct ticket was quarantined
assert (
    conflict_quarantined["Ticket_ID"]
    == df.iloc[0]["Ticket_ID"]
).all()

print("\nConflicting duplicate test passed.")