
"""Engineering calculation functions for the Day 1 project."""


def _require_positive(name, value):
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero.")


def calculate_batch_volume(mass_kg, density_kg_per_l):
    """Calculate batch volume from mass and density."""

    _require_positive("Mass", mass_kg)
    _require_positive("Density", density_kg_per_l)

    volume = mass_kg / density_kg_per_l

    return volume


def calculate_occupancy(batch_volume_l, reactor_volume_l):
    """Calculate reactor volume occupancy percentage."""

    _require_positive("Batch volume", batch_volume_l)
    _require_positive("Reactor volume", reactor_volume_l)

    occupancy = (batch_volume_l / reactor_volume_l) * 100

    return occupancy


def calculate_heating_time_minutes(
    mass_kg,
    cp_kj_per_kg_k,
    delta_t_c,
    heater_power_kw,
    efficiency=1.0
):
    """Estimate heating time in minutes."""

    _require_positive("Mass", mass_kg)
    _require_positive("Heat capacity", cp_kj_per_kg_k)
    _require_positive("Temperature increase", delta_t_c)
    _require_positive("Heater power", heater_power_kw)

    if not 0 < efficiency <= 1:
        raise ValueError("Efficiency must be greater than 0 and at most 1.")

    heat_required_kj = mass_kg * cp_kj_per_kg_k * delta_t_c

    effective_power_kw = heater_power_kw * efficiency

    time_seconds = heat_required_kj / effective_power_kw

    time_minutes = time_seconds / 60

    return time_minutes
