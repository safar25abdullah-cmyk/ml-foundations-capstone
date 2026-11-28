# ML Foundations Capstone with Input Validation

This Python project cleans a 20,000-listing sample of used vehicles, builds features, and explores how listed prices relate to vehicle age, mileage, and type.

## Run the notebooks

1. Install the dependencies with `python -m pip install -r requirements.txt`.
2. Copy the original capstone sample to `data/raw/vehicles_sample_20000.csv`.
3. From the project root, run `01_cleaning.ipynb`, `02_features.ipynb`, `03_eda.ipynb`, and `04_math.ipynb` in order using PyCharm or Jupyter.

The original archive supplies the source CSV. Raw and derived CSV files are kept in `data/` locally. The notebooks regenerate the cleaned data, engineered data, and chart used in `report.md`.

## Input checks

The cleaning notebook checks for an empty file or missing required columns before analysis. Run the checks with `python -m unittest discover -s tests -v`.
