"""Extract raw media metrics from a CSV file."""
from pathlib import Path
import pandas as pd


def extract_csv(file_path: Path) -> pd.DataFrame:
    """Read a CSV file and return its rows as a DataFrame."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input CSV was not found: {file_path}")

    try:
        return pd.read_csv(file_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"Input CSV is empty: {file_path}") from exc
    except pd.errors.ParserError as exc:
        raise ValueError(f"Could not parse input CSV: {file_path}. Check its columns and formatting.") from exc
