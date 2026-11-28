-- WHERE keeps only the rows that pass a test

SELECT title, genre, plays FROM songs WHERE genre = 'rock';

SELECT title, plays FROM songs WHERE plays > 5000 AND genre = 'pop';

SELECT title FROM songs WHERE title LIKE '%Lantern%';
