from src.batch_processor import (
    calculate_average_yield, find_low_yield_batches,
    find_batches_above_temperature, find_highest_yield_batch,
    summarise_batches,
)

batches = [
    {"batch_id": "B001", "temperature": 75, "agitation_rpm": 120, "yield": 86},
    {"batch_id": "B002", "temperature": 78, "agitation_rpm": 130, "yield": 91},
    {"batch_id": "B003", "temperature": 82, "agitation_rpm": 150, "yield": 94},
    {"batch_id": "B004", "temperature": 68, "agitation_rpm": 110, "yield": 79},
    {"batch_id": "B005", "temperature": 80, "agitation_rpm": 140, "yield": 92},
    {"batch_id": "B006", "temperature": 72, "agitation_rpm": 115, "yield": 83},
]

def main():
    summary = summarise_batches(batches)
    print("\nMULTI-BATCH MANUFACTURING DATA PROCESSOR")
    print("----------------------------------------")
    print(f"Number of batches : {summary['batch_count']}")
    print(f"Average yield     : {summary['average_yield']:.2f}%")
    print(f"Highest yield     : {summary['highest_yield']:.2f}%")

    print("\nBatches below 85% yield:")
    for batch in find_low_yield_batches(batches, 85):
        print(f"  {batch['batch_id']}: {batch['yield']}%")

    print("\nBatches above 78°C:")
    for batch in find_batches_above_temperature(batches, 78):
        print(f"  {batch['batch_id']}: {batch['temperature']}°C")

    best = find_highest_yield_batch(batches)
    print(f"\nHighest-yield batch: {best['batch_id']} ({best['yield']}%)")

if __name__ == "__main__":
    main()
