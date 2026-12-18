"""Engineering calculation functions for the Day 1 project."""


def _require_positive(name: str, value: float) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero.")


def calculate_batch_volume(mass_kg: float, density_kg_per_l: float) -> float:
    """Calculate approximate volume from mass and average density."""
    _require_positive("Mass", mass_kg)
    _require_positive("Density", density_kg_per_l)
    return mass_kg / density_kg_per_l


def calculate_occupancy(batch_volume_l: float, reactor_volume_l: float) -> float:
    """Return nominal volume occupancy as a percentage."""
    _require_positive("Batch volume", batch_volume_l)
    _require_positive("Reactor volume", reactor_volume_l)
    return (batch_volume_l / reactor_volume_l) * 100


def calculate_heating_time_minutes(
    mass_kg: float,
    cp_kj_per_kg_k: float,
    delta_t_c: float,
    heater_power_kw: float,
    efficiency: float = 1.0,
) -> float:
    """
    Estimate heating time in minutes.

    Uses Q = m * Cp * delta_T and time = Q / (effective power).
    Since 1 kW = 1 kJ/s, convert seconds to minutes by dividing by 60.
    """
    _require_positive("Mass", mass_kg)
    _require_positive("Heat capacity", cp_kj_per_kg_k)
    _require_positive("Temperature increase", delta_t_c)
    _require_positive("Heater power", heater_power_kw)

    if not 0 < efficiency <= 1:
        raise ValueError("Efficiency must be greater than 0 and at most 1.")

    heat_required_kj = mass_kg * cp_kj_per_kg_k * delta_t_c
    effective_power_kw = heater_power_kw * efficiency
    time_seconds = heat_required_kj / effective_power_kw
    return time_seconds / 60
