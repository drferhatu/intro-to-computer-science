-- music.sql · builds the small music database used in week 11
-- Create the database file with:   sqlite3 music.db < music.sql
-- (The artists and songs are invented.)

DROP TABLE IF EXISTS songs;
DROP TABLE IF EXISTS artists;

CREATE TABLE artists (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    country TEXT NOT NULL
);

CREATE TABLE songs (
    id        INTEGER PRIMARY KEY,
    title     TEXT NOT NULL,
    artist_id INTEGER NOT NULL,
    genre     TEXT NOT NULL,
    seconds   INTEGER NOT NULL,
    plays     INTEGER NOT NULL,
    FOREIGN KEY (artist_id) REFERENCES artists(id)
);

INSERT INTO artists (id, name, country) VALUES
    (1, 'Mavi Kule',      'Türkiye'),
    (2, 'Neon Harbor',    'United Kingdom'),
    (3, 'Luna Vega',      'Spain'),
    (4, 'Kuzey Işığı',    'Türkiye'),
    (5, 'Paper Lanterns', 'United States');

INSERT INTO songs (id, title, artist_id, genre, seconds, plays) VALUES
    (1,  'Gece Treni',        1, 'pop',        198, 5400),
    (2,  'Sahil Yolu',        1, 'pop',        215, 3100),
    (3,  'Yağmurdan Sonra',   1, 'rock',       242, 1800),
    (4,  'Harbor Lights',     2, 'electronic', 187, 7200),
    (5,  'Midnight Signal',   2, 'electronic', 224, 2600),
    (6,  'Low Tide',          2, 'pop',        201,  950),
    (7,  'Luna Llena',        3, 'pop',        176, 8800),
    (8,  'Calle Vieja',       3, 'rock',       233, 1200),
    (9,  'Fırat''ın Kıyısı',  4, 'rock',       258, 4300),
    (10, 'Harput Akşamı',     4, 'rock',       221, 3900),
    (11, 'Kar Sesi',          4, 'pop',        190,  700),
    (12, 'Paper Moon',        5, 'pop',        183, 6100),
    (13, 'Slow Lantern',      5, 'electronic', 264, 1500),
    (14, 'Last Bus Home',     5, 'rock',       207, 2900);
