from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = (
    "condition", "cylinders", "drive", "fuel", "lat", "long",
    "manufacturer", "model", "odometer", "paint_color", "posting_date",
    "price", "region", "state", "title_status", "transmission", "type", "year",
)


def load_vehicle_sample(path):
    """Read the source CSV and check the columns used by the cleaning notebook."""
    path = Path(path)
    try:
        sample = pd.read_csv(path)
    except FileNotFoundError as error:
        raise FileNotFoundError(f"Vehicle sample is missing: {path}") from error
    except pd.errors.EmptyDataError as error:
        raise ValueError(f"Vehicle sample is empty: {path}") from error

    missing = [column for column in REQUIRED_COLUMNS if column not in sample.columns]
    if missing:
        raise ValueError(f"Vehicle sample is missing required columns: {', '.join(missing)}")
    if sample.empty:
        raise ValueError(f"Vehicle sample has no rows: {path}")
    return sample
