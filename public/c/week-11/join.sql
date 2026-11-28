-- JOIN puts two tables side by side, matching songs.artist_id with artists.id

SELECT songs.title, artists.name, artists.country
FROM songs
JOIN artists ON songs.artist_id = artists.id
WHERE songs.plays > 5000;

-- JOIN + GROUP BY: who is the most played artist?
SELECT artists.name, SUM(songs.plays) AS total_plays
FROM songs
JOIN artists ON songs.artist_id = artists.id
GROUP BY artists.name
ORDER BY total_plays DESC;
