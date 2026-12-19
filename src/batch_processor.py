"""Data-processing functions matching the Excel workbook's column names."""

REQUIRED_COLUMNS = {
    "Batch_ID",
    "Temperature_C",
    "Pressure_bar",
    "Agitation_RPM",
    "Reaction_Time_hr",
    "Catalyst_Loading_pct",
    "Solvent_Quantity_kg",
    "Cooling_Rate_C_per_min",
    "Raw_Material_Purity_pct",
    "Moisture_Content_pct",
    "Batch_Yield_pct",
    "Batch_Status",
}


def validate_batches(data):
    """Validate that a pandas DataFrame has the expected columns and records."""
    if data.empty:
        raise ValueError("The batch dataset is empty.")

    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")


def calculate_average_yield(data):
    validate_batches(data)
    return float(data["Batch_Yield_pct"].mean())


def find_low_yield_batches(data, threshold=80):
    validate_batches(data)
    return data.loc[data["Batch_Yield_pct"] < threshold].copy()


def find_batches_above_temperature(data, threshold=85):
    validate_batches(data)
    return data.loc[data["Temperature_C"] > threshold].copy()


def find_highest_yield_batch(data):
    validate_batches(data)
    row_index = data["Batch_Yield_pct"].idxmax()
    return data.loc[row_index]


def summarise_batches(data):
    validate_batches(data)
    return {
        "batch_count": int(len(data)),
        "average_yield": calculate_average_yield(data),
        "low_yield_count": int((data["Batch_Yield_pct"] < 80).sum()),
        "high_yield_count": int((data["Batch_Yield_pct"] >= 90).sum()),
    }

