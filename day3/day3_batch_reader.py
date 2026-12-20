
import csv


def read_batch_data(filename):

    batches = []

    try:
        with open(filename, "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                batch = {
                    "Batch_ID": row["Batch_ID"],
                    "Temperature": float(row["Temperature"]),
                    "Yield": float(row["Yield"])
                }

                batches.append(batch)

        return batches

    except FileNotFoundError:
        print("Error: Dataset file not found")
        return []

    except ValueError:
        print("Error: Invalid numerical data detected")
        return []


def analyse_batches(batches):

    if not batches:
        print("No valid batch records available")
        return

    total_yield = 0
    low_yield_batches = []
    high_temperature_batches = []

    highest_batch = batches[0]

    for batch in batches:

        total_yield += batch["Yield"]

        if batch["Yield"] < 85:
            low_yield_batches.append(batch)

        if batch["Temperature"] > 78:
            high_temperature_batches.append(batch)

        if batch["Yield"] > highest_batch["Yield"]:
            highest_batch = batch

    average_yield = total_yield / len(batches)

    print("\nPHARMACEUTICAL BATCH ANALYSIS")
    print("------------------------------")

    print("Total batches:", len(batches))
    print("Average yield:", round(average_yield, 2), "%")

    print("\nLow yield batches:")
    for batch in low_yield_batches:
        print(batch["Batch_ID"], batch["Yield"])

    print("\nHigh temperature batches:")
    for batch in high_temperature_batches:
        print(batch["Batch_ID"], batch["Temperature"])

    print("\nHighest yield batch:")
    print(highest_batch)


# Main programme

filename = "batch_data.csv"

batch_data = read_batch_data(filename)

analyse_batches(batch_data)
