"""Interactive command-line Chemical Engineering Calculator (Day 1)."""

from src.engineering import (
    calculate_batch_volume,
    calculate_occupancy,
    calculate_heating_time_minutes,
)


def get_positive_float(prompt: str) -> float:
    """Ask until the user enters a valid positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a value greater than zero.")
                continue
            return value
        except ValueError:
            print("Please enter a number, for example 200 or 78.5.")


def main() -> None:
    print("\nCHEMICAL ENGINEERING CALCULATOR – DAY 1")
    print("---------------------------------------")

    batch_mass = get_positive_float("Total batch mass (kg): ")
    density = get_positive_float("Average batch density (kg/L): ")
    reactor_volume = get_positive_float("Reactor nominal volume (L): ")
    cp = get_positive_float("Average heat capacity (kJ/kg.K): ")
    delta_t = get_positive_float("Temperature increase (deg C): ")
    heater_power = get_positive_float("Available heating power (kW): ")
    efficiency_percent = get_positive_float("Estimated heating efficiency (%): ")

    if efficiency_percent > 100:
        print("Efficiency cannot exceed 100%.")
        return

    batch_volume = calculate_batch_volume(batch_mass, density)
    occupancy = calculate_occupancy(batch_volume, reactor_volume)
    heating_time = calculate_heating_time_minutes(
        batch_mass, cp, delta_t, heater_power, efficiency_percent / 100
    )

    print("\nENGINEERING ESTIMATE")
    print("--------------------")
    print(f"Estimated batch volume : {batch_volume:.2f} L")
    print(f"Reactor occupancy      : {occupancy:.2f}%")
    print(f"Estimated heating time : {heating_time:.2f} minutes")

    if occupancy > 100:
        print("WARNING: Estimated batch volume exceeds nominal reactor volume.")
    else:
        print("Volume check: Batch volume is within nominal reactor volume.")

    print("\nIMPORTANT ASSUMPTIONS")
    print("- Density is treated as constant.")
    print("- Batch is treated as having a uniform average heat capacity.")
    print("- Heating power and efficiency are treated as constant.")
    print("- Heat losses, vessel thermal mass and phase changes are not modelled.")
    print("- This is an educational estimate, not an operating instruction.")


if __name__ == "__main__":
    main()
