"""Load cleaned media records into a local SQLite database."""
import sqlite3
from pathlib import Path
import pandas as pd

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS videos (
    video_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    channel TEXT NOT NULL,
    category TEXT NOT NULL,
    country TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS daily_metrics (
    video_id TEXT NOT NULL,
    snapshot_date TEXT NOT NULL,
    views INTEGER NOT NULL CHECK (views >= 0),
    likes INTEGER NOT NULL CHECK (likes >= 0),
    comments INTEGER NOT NULL CHECK (comments >= 0),
    PRIMARY KEY (video_id, snapshot_date),
    FOREIGN KEY (video_id) REFERENCES videos(video_id)
);
"""


def load_to_sqlite(data: pd.DataFrame, database_path: Path) -> int:
    """Upsert video metadata and daily metrics; return number of processed rows."""
    database_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(database_path) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(SCHEMA)

        for row in data.itertuples(index=False):
            connection.execute(
                """INSERT INTO videos (video_id, title, channel, category, country)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(video_id) DO UPDATE SET
                     title = excluded.title,
                     channel = excluded.channel,
                     category = excluded.category,
                     country = excluded.country""",
                (row.video_id, row.title, row.channel, row.category, row.country),
            )
            connection.execute(
                """INSERT INTO daily_metrics
                     (video_id, snapshot_date, views, likes, comments)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(video_id, snapshot_date) DO UPDATE SET
                     views = excluded.views,
                     likes = excluded.likes,
                     comments = excluded.comments""",
                (row.video_id, row.snapshot_date, int(row.views), int(row.likes), int(row.comments)),
            )

    return len(data)
