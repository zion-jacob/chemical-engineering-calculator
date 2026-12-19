"""Reusable functions for analysing synthetic batch records."""

def validate_batches(batches):
    if not batches:
        raise ValueError("At least one batch record is required.")

    required = {"batch_id", "temperature", "agitation_rpm", "yield"}
    for index, batch in enumerate(batches):
        if not isinstance(batch, dict):
            raise TypeError(f"Batch record {index} must be a dictionary.")
        missing = required - batch.keys()
        if missing:
            raise ValueError(f"Batch record {index} is missing: {sorted(missing)}")
        for key in ("temperature", "agitation_rpm", "yield"):
            if not isinstance(batch[key], (int, float)):
                raise TypeError(f"{key} in batch record {index} must be numeric.")
        if batch["agitation_rpm"] < 0:
            raise ValueError("Agitation speed cannot be negative.")
        if not 0 <= batch["yield"] <= 100:
            raise ValueError("Yield must be between 0 and 100.")

def calculate_average_yield(batches):
    validate_batches(batches)
    total = 0
    for batch in batches:
        total = total + batch["yield"]
    return total / len(batches)

def find_low_yield_batches(batches, threshold):
    validate_batches(batches)
    selected = []
    for batch in batches:
        if batch["yield"] < threshold:
            selected.append(batch)
    return selected

def find_batches_above_temperature(batches, threshold):
    validate_batches(batches)
    selected = []
    for batch in batches:
        if batch["temperature"] > threshold:
            selected.append(batch)
    return selected

def find_highest_yield_batch(batches):
    validate_batches(batches)
    highest = batches[0]
    for batch in batches:
        if batch["yield"] > highest["yield"]:
            highest = batch
    return highest

def summarise_batches(batches):
    validate_batches(batches)
    best = find_highest_yield_batch(batches)
    return {
        "batch_count": len(batches),
        "average_yield": calculate_average_yield(batches),
        "highest_yield": best["yield"],
        "highest_yield_batch_id": best["batch_id"],
    }
