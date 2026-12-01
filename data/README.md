# Data folder

`raw/media_metrics.csv` is a small, hand-created **synthetic teaching dataset**.
It is not collected from YouTube, Nielsen, or any real people or accounts.

The sample includes multiple reporting dates, categories, channels, and a few
intentional data-quality problems (a repeated video/date pair, an invalid date,
a missing video ID, and a negative view count) so that the validation stage can
be demonstrated.

Expected columns:

| Column | Meaning |
|---|---|
| `snapshot_date` | Date on which the metric snapshot is represented |
| `video_id` | Synthetic identifier for a piece of video content |
| `title` | Example video title |
| `channel` | Example publisher/channel name |
| `category` | Example content category |
| `country` | Two-letter market code |
| `views` | Example view count |
| `likes` | Example like count; a missing value is treated as zero |
| `comments` | Example comment count; a missing value is treated as zero |

Replace this file with a dataset you are permitted to use. Keep the same column
names, or update the extraction/transform steps to match your source.
