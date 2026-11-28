# SQL from Python: the database answers, Python does the rest
# sqlite3 is part of Python: nothing to install.

import sqlite3

db = sqlite3.connect("music.db")

genre = input("Genre: ")

# The ? is a placeholder. Python sends the value separately; it can never become part of the command.
rows = db.execute("SELECT title, plays FROM songs WHERE genre = ? ORDER BY plays DESC", (genre,))

for title, plays in rows:
    print(f"{title:20} {plays}")

db.close()
