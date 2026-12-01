# MediaPulse - interview preparation

## 30-second project explanation

"MediaPulse is a beginner-level batch data pipeline for media content metrics.
It reads a CSV file, standardizes fields, checks data quality, stores accepted
records in SQLite, and runs SQL queries to create summary reports. I built it
to practise the main ETL stages and understand how structured media metrics
can be prepared for analysis."

## Explain the pipeline in order

1. **Extract:** `src/extract.py` reads the source CSV into a Pandas DataFrame.
2. **Transform:** `src/transform.py` checks the expected columns, trims text,
   standardizes country codes, parses dates, and converts metric columns to numbers.
3. **Validate:** `src/validate.py` checks required values and non-negative counts.
   Earlier duplicate video/date rows are rejected and the latest row is retained.
   Missing likes/comments are set to zero because they are optional in this sample.
4. **Load:** `src/load.py` stores video details and daily metrics in SQLite.
   The composite primary key is `(video_id, snapshot_date)`.
5. **Analyse:** `src/analyze.py` runs SQL queries and exports CSV reports.

## Likely questions

**What is ETL?**
Extract means reading data from a source; transform means cleaning and changing
it into a consistent format; load means storing the prepared data in a target
system such as a database.

**Why did you use SQLite?**
It is a lightweight relational database that is easy to run locally and is
sufficient for demonstrating tables, keys, joins, and SQL queries.

**Why is validation needed?**
Bad dates, missing IDs, negative counts, and duplicate records can lead to
incorrect reports. Validation catches these issues before loading.

**What is a primary key in this project?**
`video_id` identifies a video in the `videos` table. In `daily_metrics`, the
combination of `video_id` and `snapshot_date` identifies one daily snapshot.

**What does idempotent loading mean here?**
The pipeline uses SQLite upserts. Running the same input again updates the
matching video/date record rather than adding a second copy of that key.

**Is this Nielsen audience measurement data?**
No. The included data is synthetic and represents example content-level metrics.
It does not measure unique viewers, reach, ratings, or real audience behaviour.

## Be clear about the project scope

This is a local batch ETL learning project. It does not currently use Kafka,
Spark, Airflow, a cloud data warehouse, a live API, or real audience data.
Do not claim those technologies or capabilities in an interview unless you
have separately implemented and tested them.
