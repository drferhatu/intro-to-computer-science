-- ORDER BY sorts the answer; LIMIT cuts it. Together: a "top 3".

SELECT title, plays FROM songs ORDER BY plays DESC LIMIT 3;

SELECT title, seconds FROM songs WHERE genre = 'pop' ORDER BY seconds;
