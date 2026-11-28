-- food.sql · the database of a small food-delivery app (invented data)
-- run.py and the checks build the database from this file. Do not edit it.

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS restaurants;

CREATE TABLE restaurants (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    cuisine TEXT NOT NULL,
    rating  REAL NOT NULL
);

CREATE TABLE orders (
    id            INTEGER PRIMARY KEY,
    restaurant_id INTEGER NOT NULL,
    customer      TEXT NOT NULL,
    total         INTEGER NOT NULL,      -- price in TL
    minutes       INTEGER NOT NULL,      -- delivery time
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(id)
);

INSERT INTO restaurants (id, name, cuisine, rating) VALUES
    (1, 'Harput Sofrası', 'kebab',   4.7),
    (2, 'Pizza Fırat',    'pizza',   4.2),
    (3, 'Burger Kampüs',  'burger',  3.9),
    (4, 'Lahmacun 23',    'kebab',   4.8),
    (5, 'Sushi Mavi',     'sushi',   4.5),
    (6, 'Tatlı Köşe',     'dessert', 4.4);

INSERT INTO orders (id, restaurant_id, customer, total, minutes) VALUES
    (1,  1, 'Ada',    420, 35),
    (2,  2, 'Bora',   260, 28),
    (3,  3, 'Ada',    180, 22),
    (4,  4, 'Cem',    150, 18),
    (5,  1, 'Deniz',  510, 41),
    (6,  5, 'Ada',    640, 47),
    (7,  2, 'Cem',    310, 30),
    (8,  6, 'Bora',   120, 15),
    (9,  4, 'Ada',    210, 20),
    (10, 3, 'Elif',   240, 26),
    (11, 1, 'Bora',   380, 33),
    (12, 5, 'Deniz',  720, 52),
    (13, 6, 'Elif',    95, 12),
    (14, 4, 'Bora',   165, 19),
    (15, 2, 'Ada',    290, 27),
    (16, 1, 'Elif',   455, 38);
