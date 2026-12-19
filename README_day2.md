# Day 2 – Multi-Batch Manufacturing Data Processor

A beginner-friendly Python project demonstrating lists, dictionaries, `for` loops, conditions, functions, and validation using synthetic batch records.

## Features
- Stores multiple batch records as a list of dictionaries.
- Calculates average batch yield.
- Filters batches below a yield threshold.
- Filters batches above a temperature threshold.
- Identifies the highest-yield batch.
- Produces a summary and includes unit tests.

## Run
```bash
python main_day2.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Data and limitations
The sample records are synthetic and illustrative, not real plant data or validated process limits. This project performs descriptive calculations and threshold filtering; it does not establish causation between process parameters and yield and is not a validated process-monitoring system.

## Concepts
- List: collection of batch records.
- Dictionary: one batch represented by key-value pairs.
- For loop: iterates over records.
- Condition: selects records matching a criterion.
- Function: packages reusable processing logic.

