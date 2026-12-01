"""Clean and standardize raw media metrics."""
import pandas as pd

REQUIRED_COLUMNS = [
    "snapshot_date",
    "video_id",
    "title",
    "channel",
    "category",
    "country",
    "views",
    "likes",
    "comments",
]
TEXT_COLUMNS = ["video_id", "title", "channel", "category", "country"]
NUMERIC_COLUMNS = ["views", "likes", "comments"]


def transform_data(raw_data: pd.DataFrame) -> pd.DataFrame:
    """Return a normalized copy of the source data.

    Required columns must exist. Invalid dates and numeric values are converted
    to missing values so the validation step can report them clearly.
    """
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in raw_data.columns]
    if missing_columns:
        raise ValueError(
            "The input CSV is missing required column(s): " + ", ".join(missing_columns)
        )

    data = raw_data[REQUIRED_COLUMNS].copy()

    for column in TEXT_COLUMNS:
        data[column] = data[column].fillna("").astype(str).str.strip()

    data["snapshot_date"] = pd.to_datetime(
        data["snapshot_date"], errors="coerce"
    ).dt.strftime("%Y-%m-%d")

    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    # Country is represented as a two-letter code in this sample dataset.
    data["country"] = data["country"].str.upper()

    return data
