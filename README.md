# Chemical Engineering Calculator – Day 1

A beginner-friendly Python command-line application for preliminary chemical engineering calculations.

## Features

- Estimates batch volume from mass and average density.
- Calculates nominal reactor volume occupancy.
- Estimates sensible-heat duty using `Q = m × Cp × ΔT`.
- Estimates heating time using available heater power and an assumed efficiency.
- Validates positive inputs and includes basic automated tests.

## Engineering equations

### Batch volume

`V = m / rho`

Where:
- `V` = estimated batch volume (L)
- `m` = total batch mass (kg)
- `rho` = average batch density (kg/L)

### Nominal reactor occupancy

`Occupancy (%) = (Batch volume / Nominal reactor volume) × 100`

This is a simple geometric screening calculation. It is not a reactor filling recommendation.

### Sensible heat requirement

`Q = m × Cp × ΔT`

Where:
- `Q` = heat required (kJ)
- `m` = mass (kg)
- `Cp` = average heat capacity (kJ/kg.K)
- `ΔT` = temperature increase (K or numerically equivalent temperature difference in °C)

### Heating time estimate

`Time (minutes) = Q / (Power (kW) × Efficiency) / 60`

This works because 1 kW = 1 kJ/s.

## Run the application

Python 3.10 or later is recommended. No third-party packages are required.

```bash
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Example learning scenario

For a hypothetical 200 kg batch:
- Average density: 1.0 kg/L
- Reactor nominal volume: 500 L
- Average heat capacity: 2.0 kJ/kg.K
- Temperature increase: 40 °C
- Heater power: 20 kW
- Heating efficiency: 80%

Expected estimates:
- Batch volume: 200 L
- Nominal occupancy: 40%
- Heating time: 16.67 minutes

## Assumptions and limitations

This is an educational screening tool, not an equipment-sizing or operating procedure. It assumes constant density, constant average heat capacity, constant effective heating power and uniform batch temperature. It does not account for vessel thermal mass, heat losses, jacket/coil limitations, changing heat capacity, phase changes, boiling, viscosity effects, agitation, fouling, heat-transfer coefficients or control-system constraints.

Do not use the output to set plant operating conditions. Validate calculations and equipment limits with approved engineering procedures and qualified reviewers.

## Project structure

```text
chemical_engineering_calculator_day1/
├── main.py
├── README.md
├── src/
│   ├── __init__.py
│   └── engineering.py
└── tests/
    └── test_engineering.py
```

## Future development

- Add CSV batch-data import with Pandas.
- Add graphical plots and exploratory analysis.
- Build a Streamlit interface.
- Add reactor-specific constraints and validated engineering models.
- Add historical batch analytics and predictive modelling.
