"""Day 2: analyse the synthetic pharmaceutical batch Excel workbook."""

from pathlib import Path
import pandas as pd

from src.batch_processor import (
    summarise_batches,
    find_low_yield_batches,
    find_batches_above_temperature,
    find_highest_yield_batch,
)

DATA_FILE = Path("data") / "pharmaceutical_manufacturing_10000_synthetic_batches.xlsx"


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {DATA_FILE}. Put the Excel workbook inside the data folder."
        )

    data = pd.read_excel(DATA_FILE, sheet_name="Batch_Data")

    print("\nPHARMACEUTICAL BATCH DATA ANALYSIS")
    print("---------------------------------")
    print(f"Rows and columns: {data.shape}")
    print(f"Average yield: {data['Batch_Yield_pct'].mean():.2f}%")
    print(f"Average temperature: {data['Temperature_C'].mean():.2f} °C")

    summary = summarise_batches(data)
    print(f"Batches below 80% yield: {summary['low_yield_count']}")
    print(f"Batches above 90% yield: {summary['high_yield_count']}")

    low_batches = find_low_yield_batches(data, threshold=80)
    print("\nFirst five batches below 80% yield:")
    print(low_batches[["Batch_ID", "Temperature_C", "Batch_Yield_pct"]].head().to_string(index=False))

    hot_batches = find_batches_above_temperature(data, threshold=85)
    print(f"\nBatches above 85°C: {len(hot_batches)}")

    best = find_highest_yield_batch(data)
    print(
        f"\nHighest-yield batch: {best['Batch_ID']} "
        f"({best['Batch_Yield_pct']:.2f}%)"
    )


if __name__ == "__main__":
    main()

