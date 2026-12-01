"""Validate rows and separate accepted, rejected, and duplicate records."""
import pandas as pd

REQUIRED_VALUE_COLUMNS = ["snapshot_date", "video_id", "views"]
COUNT_COLUMNS = ["views", "likes", "comments"]


def validate_data(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (valid_rows, rejected_rows).

    Rules:
    - video_id, snapshot_date, and views are required.
    - view, like, and comment counts cannot be negative.
    - missing likes/comments are accepted and later stored as zero.
    - for duplicate video_id + snapshot_date pairs, the last row is kept;
      earlier copies are written to the rejected-records output.
    """
    accepted_records = []
    rejected_records = []

    for _, row in data.iterrows():
        reasons = []
        for column in REQUIRED_VALUE_COLUMNS:
            value = row[column]
            if pd.isna(value) or (isinstance(value, str) and not value.strip()):
                reasons.append(f"Missing required value: {column}")

        for column in COUNT_COLUMNS:
            value = row[column]
            if pd.notna(value) and value < 0:
                reasons.append(f"Negative count is not allowed: {column}")

        record = row.to_dict()
        if reasons:
            record["reject_reason"] = "; ".join(reasons)
            rejected_records.append(record)
        else:
            accepted_records.append(record)

    valid = pd.DataFrame(accepted_records, columns=list(data.columns))
    rejected = pd.DataFrame(rejected_records, columns=[*data.columns, "reject_reason"])

    if not valid.empty:
        duplicate_mask = valid.duplicated(
            subset=["video_id", "snapshot_date"], keep="last"
        )
        duplicate_rows = valid.loc[duplicate_mask].copy()
        if not duplicate_rows.empty:
            duplicate_rows["reject_reason"] = (
                "Duplicate video_id + snapshot_date; latest row retained"
            )
            rejected = pd.concat([rejected, duplicate_rows], ignore_index=True)
        valid = valid.loc[~duplicate_mask].copy()

        # Interaction counts are optional in the source. Store absent values as zero.
        valid["likes"] = valid["likes"].fillna(0).astype("int64")
        valid["comments"] = valid["comments"].fillna(0).astype("int64")
        valid["views"] = valid["views"].astype("int64")

        for column in ["title", "channel", "category", "country"]:
            valid[column] = valid[column].replace("", "Unknown")

    return valid.reset_index(drop=True), rejected.reset_index(drop=True)
