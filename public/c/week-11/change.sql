-- Changing data: INSERT adds a row, UPDATE changes rows, DELETE removes rows

INSERT INTO songs (title, artist_id, genre, seconds, plays)
VALUES ('Yeni Şarkı', 4, 'pop', 200, 0);

UPDATE songs SET plays = plays + 1 WHERE title = 'Yeni Şarkı';

SELECT id, title, plays FROM songs WHERE artist_id = 4;

DELETE FROM songs WHERE title = 'Yeni Şarkı';

SELECT COUNT(*) FROM songs;
