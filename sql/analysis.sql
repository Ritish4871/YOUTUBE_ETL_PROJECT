-- MediaPulse SQL analysis examples.
-- Run these statements against outputs/mediapulse.db using SQLite.

-- 1. Latest reported metrics for each video.
SELECT v.video_id, v.title, v.channel, v.category, v.country,
       m.snapshot_date, m.views, m.likes, m.comments,
       ROUND(100.0 * (m.likes + m.comments) / NULLIF(m.views, 0), 2)
           AS engagement_rate_pct
FROM daily_metrics AS m
JOIN videos AS v ON v.video_id = m.video_id
WHERE m.snapshot_date = (SELECT MAX(snapshot_date) FROM daily_metrics)
ORDER BY m.views DESC;

-- 2. Total reported views by content category across all snapshots.
SELECT v.category,
       COUNT(DISTINCT v.video_id) AS video_count,
       SUM(m.views) AS total_views
FROM videos AS v
JOIN daily_metrics AS m ON m.video_id = v.video_id
GROUP BY v.category
ORDER BY total_views DESC;

-- 3. Channel-level totals.
SELECT v.channel,
       COUNT(DISTINCT v.video_id) AS video_count,
       SUM(m.views) AS total_views,
       SUM(m.likes) AS total_likes,
       SUM(m.comments) AS total_comments
FROM videos AS v
JOIN daily_metrics AS m ON m.video_id = v.video_id
GROUP BY v.channel
ORDER BY total_views DESC;

-- 4. Daily totals in the sample data.
SELECT snapshot_date,
       COUNT(DISTINCT video_id) AS videos_reported,
       SUM(views) AS total_views,
       SUM(likes) AS total_likes,
       SUM(comments) AS total_comments
FROM daily_metrics
GROUP BY snapshot_date
ORDER BY snapshot_date;
