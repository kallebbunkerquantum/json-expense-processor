# JSON Expense Processor

Python script to load, validate, and aggregate monthly expenses from a JSON file into a summary report.

## Features
- Safe file loading with handling for missing files (`FileNotFoundError`) and invalid JSON (`json.JSONDecodeError`).
- Expense classification by category (`fixo` and `variavel`).
- Ignores records with `null` values to prevent calculation errors.
- Generates a JSON summary with `total_fixo`, `total_variavel`, `total_geral`, `maior_gasto`, `quantidade_validos`, and `gasto_medio`.

## Project Structure
- `processar_gastos.py`: main script containing data loading, summary calculation, and output saving.
- `gastos.json`: sample expense input data.

## Usage
```bash
python processar_gastos.py
