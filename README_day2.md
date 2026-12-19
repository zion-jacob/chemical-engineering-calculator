# Day 2 – Excel-integrated batch data processor

This update reads the synthetic workbook created for training:

`data/pharmaceutical_manufacturing_10000_synthetic_batches.xlsx`

## Expected Excel columns

`Batch_ID`, `Batch_Mass_kg`, `Temperature_C`, `Pressure_bar`, `Agitation_RPM`, `Reaction_Time_hr`, `Catalyst_Loading_pct`, `Solvent_Quantity_kg`, `Cooling_Rate_C_per_min`, `Raw_Material_Purity_pct`, `Moisture_Content_pct`, `Batch_Yield_pct`, `Batch_Status`.

The processor checks for the columns it uses. The dataset is synthetic and must not be used for real manufacturing decisions.

## Install dependencies

```bash
pip install -r requirements_day2.txt
```

## Run

Keep the Excel workbook in the `data` folder, then run:

```bash
python main_day2.py
```

## Test

```bash
python -m unittest discover -s tests -v
```
## Concepts
- List: collection of batch records.
- Dictionary: one batch represented by key-value pairs.
- For loop: iterates over records.
- Condition: selects records matching a criterion.
- Function: packages reusable processing logic.

