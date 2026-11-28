# Hands-On Data Lab Implementation

A practical beginner-friendly data analysis project using Python, Jupyter, Pandas, NumPy, Matplotlib and Seaborn.

## Dataset
`data/raw/sales_sample.csv` is a **synthetic sample dataset generated for educational practice**. It does not represent real customer or company transactions.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal and activate again.

## Run
1. Open this folder in VS Code.
2. Install the Python and Jupyter extensions.
3. Select `.venv` as the notebook kernel.
4. Open `notebooks/hands_on_data_lab.ipynb`.
5. Run all cells from top to bottom.

## Exercises
- Environment and library version checks
- CSV loading and data inspection
- Missing values and duplicate handling
- Filtering, sorting, grouping, aggregation and calculated fields
- NumPy array operations and descriptive statistics
- Matplotlib and Seaborn visualizations
- Business questions, correlation and exports

## Project structure
- `data/raw/`: original synthetic practice dataset
- `data/processed/`: cleaned exports created by the notebook
- `notebooks/`: executable practical notebook
- `src/`: reusable analysis modules
- `outputs/`: charts and summary tables
- `report/`: project report

All results should be described as findings from the synthetic practice dataset, not real business data.
