-- One answer from many rows: COUNT, SUM, AVG, MIN, MAX

SELECT COUNT(*) FROM songs;

SELECT SUM(plays), ROUND(AVG(seconds), 1), MAX(plays) FROM songs;

-- GROUP BY: the same summary, once per group
SELECT genre, COUNT(*) AS songs, SUM(plays) AS total_plays
FROM songs
GROUP BY genre
ORDER BY total_plays DESC;
