"""Run useful SQL summaries and save the results as CSV reports."""
from pathlib import Path
import sqlite3
import pandas as pd

QUERIES = {
    "latest_video_metrics": """
        SELECT v.video_id, v.title, v.channel, v.category, v.country,
               m.snapshot_date, m.views, m.likes, m.comments,
               ROUND(100.0 * (m.likes + m.comments) / NULLIF(m.views, 0), 2)
                   AS engagement_rate_pct
        FROM daily_metrics AS m
        JOIN videos AS v ON v.video_id = m.video_id
        WHERE m.snapshot_date = (SELECT MAX(snapshot_date) FROM daily_metrics)
        ORDER BY m.views DESC;
    """,
    "category_summary": """
        SELECT v.category,
               COUNT(DISTINCT v.video_id) AS video_count,
               SUM(m.views) AS total_views,
               SUM(m.likes) AS total_likes,
               SUM(m.comments) AS total_comments
        FROM videos AS v
        JOIN daily_metrics AS m ON m.video_id = v.video_id
        GROUP BY v.category
        ORDER BY total_views DESC;
    """,
    "channel_summary": """
        SELECT v.channel,
               COUNT(DISTINCT v.video_id) AS video_count,
               SUM(m.views) AS total_views,
               SUM(m.likes) AS total_likes,
               SUM(m.comments) AS total_comments
        FROM videos AS v
        JOIN daily_metrics AS m ON m.video_id = v.video_id
        GROUP BY v.channel
        ORDER BY total_views DESC;
    """,
    "daily_totals": """
        SELECT snapshot_date,
               COUNT(DISTINCT video_id) AS videos_reported,
               SUM(views) AS total_views,
               SUM(likes) AS total_likes,
               SUM(comments) AS total_comments
        FROM daily_metrics
        GROUP BY snapshot_date
        ORDER BY snapshot_date;
    """,
}


def create_reports(database_path: Path, output_directory: Path) -> dict[str, int]:
    """Write one CSV report per query and return each report's row count."""
    output_directory.mkdir(parents=True, exist_ok=True)
    report_counts = {}

    with sqlite3.connect(database_path) as connection:
        for report_name, query in QUERIES.items():
            report = pd.read_sql_query(query, connection)
            report.to_csv(output_directory / f"{report_name}.csv", index=False)
            report_counts[report_name] = len(report)

    return report_counts
