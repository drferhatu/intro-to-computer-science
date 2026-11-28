# SQL injection: what happens when user input is glued into the command, and the one-line fix

import sqlite3

db = sqlite3.connect("music.db")

title = input("Song title: ")

# DANGEROUS: the input becomes part of the SQL text
query = f"SELECT title, plays FROM songs WHERE title = '{title}'"
print("The database receives:", query)
print("Dangerous version finds", len(db.execute(query).fetchall()), "song(s)")

# SAFE: the input travels separately, as a value
rows = db.execute("SELECT title, plays FROM songs WHERE title = ?", (title,)).fetchall()
print("Safe version finds     ", len(rows), "song(s)")

db.close()
