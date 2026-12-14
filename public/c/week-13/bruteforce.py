# How long does it take to try EVERY password? Count the possibilities and divide by the speed.

GUESSES_PER_SECOND = 10_000_000_000        # a rig of graphics cards against a fast hash: ten billion per second

alphabets = {"digits only": 10, "lowercase letters": 26, "letters and digits": 62, "all keyboard symbols": 94}


def readable(seconds):
    for unit, size in [("years", 31_536_000), ("days", 86_400), ("hours", 3_600), ("minutes", 60)]:
        if seconds >= size:
            return f"{seconds / size:,.0f} {unit}"
    return f"{seconds:.2f} seconds"


for name, symbols in alphabets.items():
    print(name)
    for length in (6, 8, 10, 12):
        possibilities = symbols ** length
        print(f"  length {length:2}: {readable(possibilities / GUESSES_PER_SECOND)}")
