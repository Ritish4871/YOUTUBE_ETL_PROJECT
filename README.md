# MediaPulse - Media Metrics ETL Pipeline

A beginner-friendly data engineering project that demonstrates a small **batch ETL pipeline** using Python, Pandas, SQLite, and SQL.

The pipeline reads media-content metric snapshots from a CSV file, cleans and validates the records, loads accepted rows into a relational database, and creates CSV reports from SQL queries.

> **Dataset note:** The included CSV is a hand-created synthetic teaching dataset. It is not real YouTube data, Nielsen data, or information about real viewers. The project demonstrates content-level metrics such as views, likes, and comments; it does not calculate unique audience, reach, or television ratings.

## Project architecture

```mermaid
flowchart TD
    A[Raw CSV file] --> B[Extract with Python and Pandas]
    B --> C[Transform: clean text, dates, and numbers]
    C --> D[Validate: required fields, counts, duplicates]
    D -->|Accepted rows| E[Load into SQLite]
    D -->|Rejected rows| F[Rejected records CSV]
    E --> G[SQL analysis queries]
    G --> H[CSV reports]
```

## Technologies

- **Python 3.10 or newer** - pipeline logic
- **Pandas** - CSV reading, data cleaning, and report export
- **SQLite** - relational database storage (included with Python)
- **SQL** - joins, grouping, aggregation, and reporting

## Folder structure

```text
MediaPulse-YouTube-ETL/
├── data/
│   ├── raw/
│   │   └── media_metrics.csv
│   ├── processed/
│   ├── rejected/
│   └── README.md
├── docs/
│   └── interview_guide.md
├── outputs/
├── sql/
│   └── analysis.sql
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── analyze.py
│   └── pipeline.py
├── tests/
│   └── test_pipeline.py
├── requirements.txt
├── run_project.bat
└── README.md
```

## Run on Windows

1. Install Python 3.10 or newer. During installation, enable **Add Python to PATH**.
2. Download or clone this repository and open its folder.
3. Double-click `run_project.bat`.

The batch file creates a virtual environment, installs Pandas, and runs the pipeline.

## Run manually (Windows CMD or terminal)

```bash
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python src/pipeline.py
```

On macOS/Linux, activate the virtual environment with:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/pipeline.py
```

## Expected outputs

After a successful run, the project creates:

| Output | Description |
|---|---|
| `data/processed/clean_media_metrics.csv` | Accepted and standardized records |
| `data/rejected/rejected_records.csv` | Rows rejected with a reason |
| `outputs/mediapulse.db` | SQLite database with `videos` and `daily_metrics` tables |
| `outputs/latest_video_metrics.csv` | Latest snapshot, sorted by views |
| `outputs/category_summary.csv` | Aggregated metrics by category |
| `outputs/channel_summary.csv` | Aggregated metrics by channel |
| `outputs/daily_totals.csv` | Aggregated metrics by snapshot date |

Generated outputs and the local database are excluded from Git using `.gitignore`. They are recreated when the pipeline runs.

## ETL logic

### 1. Extract

`src/extract.py` reads `data/raw/media_metrics.csv` into a Pandas DataFrame and provides a clear error if the file is missing or cannot be parsed.

### 2. Transform

`src/transform.py` checks that all expected columns exist, trims text fields, standardizes country codes to uppercase, parses dates, and converts metrics to numeric values.

### 3. Validate

`src/validate.py` applies these simple rules:

- `video_id`, `snapshot_date`, and `views` must be present.
- View, like, and comment counts cannot be negative.
- Missing likes/comments are allowed and stored as zero for this demonstration.
- For repeated `(video_id, snapshot_date)` pairs, the last row is kept and earlier copies are recorded as rejected.
- Empty optional text values are labelled `Unknown`.

### 4. Load

`src/load.py` creates two relational tables:

- `videos`: one row per video, with its title, channel, category, and country.
- `daily_metrics`: one row per video per snapshot date, with views, likes, and comments.

The `daily_metrics` table uses a composite primary key `(video_id, snapshot_date)`. SQLite upserts allow the same pipeline input to be run again without adding duplicate keys.

### 5. Analyse

`sql/analysis.sql` contains example SQL statements. The pipeline runs the report queries in `src/analyze.py` and saves their results as CSV files in `outputs/`.

## Run tests

Install the dependencies first, then run:

```bash
python -m unittest discover -s tests -v
```

## Use a different dataset

Place a CSV file in `data/raw/` and run:

```bash
python src/pipeline.py --input data/raw/your_file.csv
```

The CSV must contain these columns: `snapshot_date`, `video_id`, `title`, `channel`, `category`, `country`, `views`, `likes`, and `comments`. If your source has different fields, update the transform and validation logic accordingly. Only use data you have permission to use.

## Limitations and possible improvements

- This is a small local batch pipeline, not a production-scale streaming platform.
- The sample data is synthetic and contains no real audience measurements.
- SQLite is used for learning; PostgreSQL or a cloud warehouse could be explored later.
- Possible extensions include scheduled runs with Airflow, automated tests in GitHub Actions, API ingestion, and data-quality summaries.

## Attribution and project ownership

This folder contains an independently written learning implementation. It is not a copy of the original `Moksha-nagraj/youtube-etl-project` repository. The sample dataset was created for this project. You should still review, understand, and test every file before presenting the project, and describe only the work you personally complete.

## Interview preparation

See [`docs/interview_guide.md`](docs/interview_guide.md) for a short project explanation, pipeline walkthrough, likely questions, and an honest description of the project scope. Example report CSVs are included in [`examples/reports/`](examples/reports/). For first-time GitHub upload steps, see [`GITHUB_UPLOAD_GUIDE.md`](GITHUB_UPLOAD_GUIDE.md).
