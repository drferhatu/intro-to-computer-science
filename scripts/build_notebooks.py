#!/usr/bin/env python
"""Build the exploration notebooks and render them to HTML for the website.

- Writes each notebook from the cell definitions below (only if missing, unless --force).
- Optionally executes them (--execute) and renders public/notebooks/<name>.html (embedded on week and lab pages).
- C cells use `%%writefile` + `!gcc`, so the notebooks run in Colab, in a codespace and in CI (gcc required).

Usage:
  /opt/miniconda3/envs/ferhat_ml/bin/python scripts/build_notebooks.py [--execute] [--force]
"""
import os
import sys
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "notebooks"
SKIP_TAG = "skip-execution"
md = new_markdown_cell


def code(src, skip=False):
    c = new_code_cell(src)
    if skip:
        c.metadata["tags"] = [SKIP_TAG]
    return c


# ---------------------------------------------------------------------------
# WEEK 2 · bits, bytes, ASCII and pixels (Python)
# ---------------------------------------------------------------------------
WEEK02 = [
md("""# Week 2 · Explore: bits, bytes, ASCII and pixels

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. Run each cell (`Shift+Enter`), read the output, change something, run it again.
Runs in Google Colab with nothing installed."""),
md("""## 1 · Counting in binary

Python can show any number in binary with `bin()` and pad it to 8 bits with `format`."""),
code("""for n in [0, 1, 2, 5, 73, 128, 255]:
    print(f"{n:>4}  →  {n:08b}")"""),
md("""Read each row from the left: 128 64 32 16 8 4 2 1. Add the place values under the 1s and you get the number back."""),
code("""bits = "01001001"
value = sum(int(b) * 2 ** (7 - i) for i, b in enumerate(bits))
print(bits, "=", value)"""),
md("""## 2 · Text is numbers: ASCII and Unicode

`ord()` gives a character's code, `chr()` goes back. ASCII is the first 128 codes; Unicode continues from there."""),
code("""for c in "Hi!":
    print(f"{c!r:5} {ord(c):4}  {ord(c):08b}")"""),
code("""print(chr(72), chr(105), chr(33))
print("Türkçe:", [ord(c) for c in "Şğü"])
print("😂 is code point", ord("😂"), "and takes", len("😂".encode("utf-8")), "bytes in UTF-8")"""),
md("""Your name as bytes:"""),
code("""name = "Firat"          # change me
data = name.encode("utf-8")
print(len(name), "characters →", len(data), "bytes →", 8 * len(data), "bits")
print(" ".join(f"{b:08b}" for b in data))"""),
md("""## 3 · The same bits, different meanings

Two bytes can be two letters, one 16-bit number, or part of a color. Bits carry no meaning; programs do."""),
code("""two = "Hi".encode("utf-8")
print("as text   :", two.decode("utf-8"))
print("as number :", int.from_bytes(two, "big"))
print("as color  : R =", two[0], " G =", two[1], " (with B = 0 →", f"#{two[0]:02x}{two[1]:02x}00)")"""),
md("""## 4 · An image is a grid of numbers

Each pixel is three bytes (red, green, blue). Let's draw a 8×8 smiley from a grid of 0/1 and then color it."""),
code("""import numpy as np
import matplotlib.pyplot as plt

smiley = np.array([
    [0,0,1,1,1,1,0,0],
    [0,1,0,0,0,0,1,0],
    [1,0,1,0,0,1,0,1],
    [1,0,0,0,0,0,0,1],
    [1,0,1,0,0,1,0,1],
    [1,0,0,1,1,0,0,1],
    [0,1,0,0,0,0,1,0],
    [0,0,1,1,1,1,0,0],
])
print(smiley)
plt.figure(figsize=(3, 3)); plt.imshow(smiley, cmap="gray_r"); plt.axis("off"); plt.show()"""),
code("""# now in color: every pixel is (R, G, B), 0–255
rgb = np.zeros((8, 8, 3), dtype=np.uint8)
rgb[smiley == 1] = (238, 90, 31)     # orange for the 1s
rgb[smiley == 0] = (246, 246, 242)   # paper for the 0s
print("one pixel:", rgb[0, 2], "→ 3 bytes")
print("whole image:", rgb.size, "bytes")
plt.figure(figsize=(3, 3)); plt.imshow(rgb); plt.axis("off"); plt.show()"""),
md("""A 1920×1080 photo is 2 073 600 pixels × 3 bytes ≈ 6.2 MB uncompressed. JPEG makes it ten times smaller by throwing away what your eye cannot see; that is an algorithm, next week's topic."""),
md("""## 5 · Why binary search wins

Count the steps needed to find one item among n, page by page (linear) and by halving (binary)."""),
code("""import math
print(f"{'n':>15} {'linear':>15} {'binary':>8}")
for n in [1_000, 1_000_000, 1_000_000_000, 8_000_000_000]:
    print(f"{n:>15,} {n:>15,} {math.ceil(math.log2(n)):>8}")"""),
md("""Eight billion people, 33 steps. That is the wow moment of week 5, seen from here."""),
]

# ---------------------------------------------------------------------------
# LAB 2 · C in a notebook
# ---------------------------------------------------------------------------
LAB02 = [
md("""# Lab 2 · Explore: C in a notebook

**Introduction to Computer Science (YMT113)** · Fall 2026

This notebook is the *playground* half of Lab 2 (and a preview for week 3). Nothing here is graded. It shows that you can write, compile and run **C** inside a
Jupyter notebook: a cell starting with `%%writefile hello.c` saves the cell as a file, and a cell starting with `!` runs a terminal command.

> Where to run it: in Google Colab (the **Open in Colab** button on the lab page; gcc is preinstalled) or in your codespace (pick the Python kernel)."""),
md("""## 1 · hello, world"""),
code("""%%writefile hello.c
#include <stdio.h>

int main(void)
{
    printf("hello, world\\n");
}"""),
code("""!gcc -o hello hello.c && ./hello"""),
md("""Two commands joined by `&&`: compile (`gcc -o hello hello.c`), and if that worked, run (`./hello`). Try removing the semicolon and running both cells again: read the error the compiler gives you."""),
md("""## 2 · Types and printf

Change the values, run again. What happens if you print an `int` with `%f`?"""),
code("""%%writefile types.c
#include <stdio.h>

int main(void)
{
    int age = 19;
    float gpa = 3.75;
    char initial = 'F';
    printf("age %i, gpa %.2f, initial %c\\n", age, gpa, initial);
    printf("an int takes %zu bytes, a float %zu, a char %zu, a double %zu\\n",
           sizeof(int), sizeof(float), sizeof(char), sizeof(double));
}"""),
code("""!gcc -o types types.c && ./types"""),
md("""## 3 · A byte as bits (the Part C program, explained)

`(n >> i) & 1` shifts the number right by `i` places and keeps only the last bit. Watch it work for one number:"""),
code("""%%writefile bits.c
#include <stdio.h>

int main(void)
{
    int n = 73;
    for (int i = 7; i >= 0; i--)
    {
        int bit = (n >> i) & 1;
        printf("i=%i  n>>i=%3i  bit=%i\\n", i, n >> i, bit);
    }
}"""),
code("""!gcc -o bits bits.c && ./bits"""),
md("""## 4 · Integer overflow, on purpose

An `int` has 32 bits. What happens one past the largest value? (We meet this properly in week 3.)"""),
code("""%%writefile overflow.c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    int big = INT_MAX;
    printf("largest int : %i\\n", big);
    big = big + 1;
    printf("plus one    : %i\\n", big);
    unsigned char byte = 255;
    byte = byte + 1;
    printf("255 + 1 in one byte: %i\\n", byte);
}"""),
code("""!gcc -Wno-overflow -o overflow overflow.c && ./overflow"""),
md("""The bits wrap around, like an odometer. This exact behavior grounded the Boeing 787 (week 3's wow moment).

## 5 · Your turn

Copy any cell, change the program, run it. Ideas: print your name and age; print 5 / 2 and 5.0 / 2; count from 1 to 10 with a `for` loop."""),
]

# ---------------------------------------------------------------------------
# LAB 3 · strings, byte by byte
# ---------------------------------------------------------------------------
LAB03 = [
md("""# Lab 3 · Explore: a string, byte by byte

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. The cells write small C programs, compile them with `gcc` and run them, so you can poke at
what a string really is. Runs in Google Colab (gcc is preinstalled) or in your codespace."""),
md("""## 1 · `HI!` is four bytes

A string ends with a zero byte, `\\0` (NUL). `printf("%s")` prints until it meets it. Let's print the bytes, including the one you never typed."""),
code("""%%writefile hi.c
#include <stdio.h>

int main(void)
{
    char s[] = "HI!";
    for (int i = 0; i < 4; i++)
    {
        printf("s[%i] = %3i  '%c'\\n", i, s[i], s[i] == 0 ? '0' : s[i]);
    }
    printf("sizeof(s) = %zu bytes\\n", sizeof s);
}"""),
code("""!gcc -o hi hi.c && ./hi"""),
md("""## 2 · Letters are numbers

Because characters are numbers, you can do arithmetic on them. `'a' + 1` is `'b'`, and `c - 'a'` is a letter's position in the alphabet. That is all a Caesar cipher needs."""),
code("""%%writefile rot.c
#include <stdio.h>

int main(void)
{
    char msg[] = "HELLO, world";
    int key = 13;
    for (int i = 0; msg[i] != '\\0'; i++)
    {
        char c = msg[i];
        if (c >= 'A' && c <= 'Z')
            c = 'A' + (c - 'A' + key) % 26;
        else if (c >= 'a' && c <= 'z')
            c = 'a' + (c - 'a' + key) % 26;
        printf("%c", c);
    }
    printf("\\n");
}"""),
code("""!gcc -o rot rot.c && ./rot"""),
md("""Run it twice: encrypting with 13 and then encrypting the result with 13 again gives the original. That is why ROT13 is its own inverse."""),
md("""## 3 · What happens without the zero

Overwrite the terminator and `printf` keeps reading memory until it happens to find a zero. The output differs from machine to machine, which is exactly the point: it is **undefined behavior**."""),
code("""%%writefile nozero.c
#include <stdio.h>

int main(void)
{
    char a[] = "HI!";
    char b[] = "bye";
    a[3] = '!';          // the NUL is gone
    printf("%s\\n", a);  // prints HI!! and then whatever follows in memory
}"""),
code("""!gcc -Wno-array-bounds -o nozero nozero.c && ./nozero"""),
md("""## 4 · The same thing in Python, for comparison

Python hides all of this: a string knows its own length and has no terminator. `ord` and `chr` are C's implicit conversions, made explicit."""),
code("""msg = "HELLO, world"
print([ord(c) for c in "HI!"])
print("".join(chr((ord(c) - 65 + 13) % 26 + 65) if c.isupper() else chr((ord(c) - 97 + 13) % 26 + 97) if c.islower() else c for c in msg))"""),
md("""## 5 · Your turn

Change the key, the message, or print each character's number next to it. Try a key of 26, then 27."""),
]

# ---------------------------------------------------------------------------
# LAB 4 · timing search and sort
# ---------------------------------------------------------------------------
LAB04 = [
md("""# Lab 4 · Explore: measure the algorithms

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. In the lab you write the algorithms in C; here you *measure* them, in Python, where the code
is short and plotting is one line. The shapes you see are the whole point of Big O."""),
md("""## 1 · Linear versus binary search: counting steps

How many elements does each search look at, as the list grows? Linear search can look at all of them. Binary search halves the list every step, so it needs about log₂ n."""),
code("""import math

def linear_steps(n):            # worst case: the target is last or missing
    return n

def binary_steps(n):            # worst case: halve until one element is left
    return math.ceil(math.log2(n)) + 1 if n > 1 else 1

print(f"{'n':>12} {'linear':>12} {'binary':>8}")
for n in [10, 100, 1_000, 1_000_000, 1_000_000_000]:
    print(f"{n:>12,} {linear_steps(n):>12,} {binary_steps(n):>8}")"""),
md("""## 2 · Sorting: time it

Three sorts on the same random lists. Bubble and selection sort are O(n²); merge sort is O(n log n). Watch what happens when n doubles."""),
code("""import random, time

def selection_sort(a):
    a = a[:]
    for i in range(len(a) - 1):
        m = min(range(i, len(a)), key=a.__getitem__)
        a[i], a[m] = a[m], a[i]
    return a

def bubble_sort(a):
    a = a[:]
    for p in range(len(a) - 1):
        swapped = False
        for j in range(len(a) - 1 - p):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]; swapped = True
        if not swapped:
            break
    return a

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def timeit(f, a):
    t = time.perf_counter(); f(a); return time.perf_counter() - t

sizes = [250, 500, 1000, 2000, 4000]
rows = {"selection": [], "bubble": [], "merge": []}
for n in sizes:
    data = [random.randint(0, 10**6) for _ in range(n)]
    rows["selection"].append(timeit(selection_sort, data))
    rows["bubble"].append(timeit(bubble_sort, data))
    rows["merge"].append(timeit(merge_sort, data))
print(f"{'n':>6} {'selection':>10} {'bubble':>10} {'merge':>10}   (seconds)")
for i, n in enumerate(sizes):
    print(f"{n:>6} {rows['selection'][i]:>10.4f} {rows['bubble'][i]:>10.4f} {rows['merge'][i]:>10.4f}")"""),
md("""Doubling n roughly **quadruples** the O(n²) times and barely more than doubles merge sort. That ratio is the fingerprint of the complexity class, and you can read it off a table without knowing anything about the hardware."""),
code("""import matplotlib.pyplot as plt

for name, ys in rows.items():
    plt.plot(sizes, ys, marker="o", label=name)
plt.xlabel("n (numbers to sort)"); plt.ylabel("seconds"); plt.title("Three sorts on the same random lists")
plt.legend(); plt.grid(alpha=0.3); plt.show()"""),
md("""## 3 · Recursion, visualized

Each call to `draw(n)` first asks `draw(n - 1)` to do its work, then adds one row. Indenting by the depth shows the calls stacking up and unwinding."""),
code("""def draw(n, depth=0):
    pad = "  " * depth
    if n <= 0:
        print(pad + "draw(0): nothing to do, return"); return
    print(pad + f"draw({n}) calls draw({n - 1})")
    draw(n - 1, depth + 1)
    print(pad + f"draw({n}) prints {'#' * n}")

draw(3)"""),
md("""## 4 · Your turn

Add insertion sort to the race, or time Python's built-in `sorted()` (Timsort, a merge-sort relative) against your merge sort. Then try n = 8000 for bubble sort and go get a coffee."""),
]

# ---------------------------------------------------------------------------
# LAB 5 · a BMP file, byte by byte
# ---------------------------------------------------------------------------
LAB05 = [
md("""# Lab 5 · Explore: a BMP file, byte by byte

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. Before you write `filter.c`, look at what a BMP file actually contains: a 54-byte header and then
pixels, three bytes each. We read it with Python here because it is short; your C program reads the same bytes.

> Where to run it: in your codespace (the `images/` folder is right there) or in Colab after uploading `images/tiny.bmp`."""),
md("""## 1 · The first 54 bytes, in hex"""),
code("""from pathlib import Path
import struct

path = Path("images/tiny.bmp") if Path("images/tiny.bmp").exists() else Path("tiny.bmp")
data = path.read_bytes()
print(len(data), "bytes in total")
print(" ".join(f"{b:02x}" for b in data[:54]))"""),
md("""`42 4d` are the ASCII codes of `B` and `M`: every BMP starts with its own signature, exactly like the file-type detection you
read about in the lecture. Let's decode the fields the way `filter.c` does with its two structs."""),
code("""bfType, bfSize, _, _, bfOffBits = struct.unpack_from("<2sIHHI", data, 0)
biSize, w, h, planes, bits, comp = struct.unpack_from("<IiiHHI", data, 14)
print("signature :", bfType.decode())
print("file size :", bfSize, "bytes")
print("pixels at :", bfOffBits, "(= 14 + 40, the two headers)")
print("width x height:", w, "x", h, "  bits per pixel:", bits)"""),
md("""## 2 · The pixels

Each pixel is three bytes in the order **blue, green, red**, rows are stored from the bottom of the image upwards,
and every row is padded with zero bytes to a multiple of 4. A 3-pixel-wide row is 9 bytes + 3 bytes of padding."""),
code("""pad = (4 - (w * 3) % 4) % 4
print("padding per row:", pad, "bytes")
p = bfOffBits
rows = []
for y in range(h):
    row = []
    for x in range(w):
        b, g, r = data[p], data[p+1], data[p+2]
        row.append((r, g, b)); p += 3
    rows.append(row); p += pad
rows = rows[::-1]            # bottom-up on disk → top-down for humans
for row in rows:
    print(row)"""),
md("""## 3 · Grayscale and reflect, in Python

The two filters you write in C, in six lines of Python, so you can check your C output against them."""),
code("""gray = [[(round((r+g+b)/3),)*3 for (r,g,b) in row] for row in rows]
mirror = [row[::-1] for row in rows]
print("gray  :", gray)
print("mirror:", mirror)"""),
md("""## 4 · See them

A 3×2 image is hard to look at; scale it up with matplotlib."""),
code("""import matplotlib.pyplot as plt
import numpy as np
fig, ax = plt.subplots(1, 3, figsize=(7, 2.2))
for a, (title, img) in zip(ax, [("original", rows), ("grayscale", gray), ("reflect", mirror)]):
    a.imshow(np.array(img, dtype=np.uint8)); a.set_title(title); a.axis("off")
plt.show()"""),
md("""## 5 · Your turn

Run `./filter grayscale images/tiny.bmp images/out.bmp` in the terminal, then point `path` at `images/out.bmp` and compare the pixels with `gray`.
Then try `firat.bmp` and `smiley.bmp`. If you want a real photo, convert any JPEG to 24-bit BMP (`convert photo.jpg -type truecolor photo.bmp` with ImageMagick, or an online converter) and run your filter on it."""),
]

# ---------------------------------------------------------------------------
# LAB 6 · how well does a hash function spread words?
# ---------------------------------------------------------------------------
LAB06 = [
md("""# Lab 6 · Explore: how well does a hash function spread words?

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. A hash table is fast only when its buckets stay short. Here you take a real word list,
try three hash functions, and *see* how evenly each one spreads the words. Use what you learn to improve `dictionary.c`.

> Where to run it: in your codespace (the `dictionaries/` folder is right there) or in Colab after uploading `dictionaries/large`."""),
md("""## 1 · Load the words"""),
code("""from pathlib import Path
path = Path("dictionaries/large") if Path("dictionaries/large").exists() else Path("large")
words = [w.strip() for w in path.read_text(errors="ignore").split() if w.strip()]
print(len(words), "words, e.g.", words[:5], "…", words[-3:])"""),
md("""## 2 · Three hash functions

The lecture's function looks at the first letter only. The second adds up all the letters. The third is **djb2**, a classic
that multiplies as it goes, so that the order of letters matters too ("tab" and "bat" land in different buckets)."""),
code("""def h_first(word, n):          # the lecture: first letter → 0..25
    return (ord(word[0].upper()) - ord("A")) % n

def h_sum(word, n):            # sum of letters
    return sum(ord(c) for c in word.lower()) % n

def h_djb2(word, n):           # djb2: h = h * 33 + c
    h = 5381
    for c in word.lower():
        h = (h * 33 + ord(c)) & 0xFFFFFFFF
    return h % n

for f in (h_first, h_sum, h_djb2):
    print(f.__name__, f("tab", 26), f("bat", 26), f("Luigi", 26))"""),
md("""## 3 · Count the bucket sizes

With N buckets and W words, a perfect spread would put W/N words in every bucket. The *longest* bucket is what decides the worst-case lookup."""),
code("""from collections import Counter

def profile(f, n):
    counts = Counter(f(w, n) for w in words)
    sizes = sorted(counts.values(), reverse=True)
    return sizes, max(sizes), len(words) / n

for n in (26, 1000, 65536):
    print(f"N = {n:>6}  ideal per bucket ≈ {len(words)/n:8.1f}")
    for f in (h_first, h_sum, h_djb2):
        sizes, longest, ideal = profile(f, n)
        used = sum(1 for s in sizes if s > 0)
        print(f"   {f.__name__:8}  longest bucket {longest:>7}   buckets used {used:>6}/{n}")"""),
md("""Read the table slowly. With 26 buckets nothing can be good: 234 000 words divided by 26 is 9 000 per bucket at best, and the
first-letter hash is far worse, because far more words start with S than with X. With 65 536 buckets djb2 keeps every bucket tiny,
and the sum-of-letters hash still has long chains, because many words share the same letters."""),
md("""## 4 · Draw it"""),
code("""import matplotlib.pyplot as plt

n = 26
fig, ax = plt.subplots(1, 3, figsize=(12, 3), sharey=True)
for a, f in zip(ax, (h_first, h_sum, h_djb2)):
    counts = Counter(f(w, n) for w in words)
    a.bar(range(n), [counts.get(i, 0) for i in range(n)])
    a.set_title(f"{f.__name__}, N = {n}"); a.set_xlabel("bucket")
ax[0].set_ylabel("words in bucket")
plt.tight_layout(); plt.show()"""),
md("""## 5 · Your turn

Copy djb2 into `dictionary.c` (it is three lines of C), raise `N` to a few tens of thousands, and run `./speller dictionaries/large texts/lecture.txt`
before and after. Watch `TIME IN check` drop. Then try `N = 1000003` and think about what you paid for the speed."""),
]

# ---------------------------------------------------------------------------
# LAB 7 · C and Python on the same task, timed
# ---------------------------------------------------------------------------
LAB07 = [
md("""# Lab 7 · Explore: C and Python on the same task, timed

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. The question of the week is *how much slower is Python, and when does it matter?*
Here you run the same job in C and in Python, time both, and then see how Python catches up by calling C.

> Runs in Colab (gcc is preinstalled) and in your codespace."""),
md("""## 1 · The same loop, in C"""),
code("""%%writefile sumloop.c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main(int argc, char *argv[])
{
    long n = argc > 1 ? atol(argv[1]) : 10000000;
    clock_t start = clock();
    long total = 0;
    for (long i = 0; i < n; i++)
    {
        total += i;
    }
    printf("C for loop     %.3f s   total = %ld\\n", (double) (clock() - start) / CLOCKS_PER_SEC, total);
}"""),
code("""!gcc -o sumloop sumloop.c && ./sumloop 10000000"""),
md("""## 2 · The same loop, in Python

`time.perf_counter()` is the stopwatch. Run the cell two or three times: the numbers wobble, the ratio does not."""),
code("""import time

n = 10_000_000

start = time.perf_counter()
total = 0
for i in range(n):
    total += i
py_loop = time.perf_counter() - start
print(f"Python for loop  {py_loop:.3f} s   total = {total}")"""),
md("""Roughly 30 to 100 times slower than C, depending on the machine. Every `total += i` in Python means: look up what `total` is,
check that it is an int, check that it has not grown past a machine word, make a new int object, re-tag `total`. C does one add."""),
md("""## 3 · Let C do the loop for you

`sum(range(n))` runs the loop inside the interpreter's own C code. NumPy goes further: an array of 10 million 64-bit ints,
summed by a C routine, with Python only asking the question."""),
code("""start = time.perf_counter()
total = sum(range(n))
builtin = time.perf_counter() - start
print(f"sum(range(n))    {builtin:.3f} s   total = {total}")

import numpy as np
start = time.perf_counter()
total = int(np.arange(n, dtype=np.int64).sum())
numpy_t = time.perf_counter() - start
print(f"numpy            {numpy_t:.3f} s   total = {total}")"""),
md("""## 4 · Draw it"""),
code("""import matplotlib.pyplot as plt

labels = ["Python loop", "sum(range)", "numpy"]
times = [py_loop, builtin, numpy_t]
plt.bar(labels, times)
plt.ylabel("seconds for 10 million additions")
plt.title("Same job, three ways (C: about 0.01 s)")
for i, t in enumerate(times):
    plt.text(i, t, f"{t:.3f}", ha="center", va="bottom")
plt.show()"""),
md("""## 5 · Strings: where Python is *not* slow

Uppercase a long text one character at a time (the C way, in Python), then with one method call. The method is C underneath."""),
code("""text = "the quick brown fox jumps over the lazy dog " * 5_000   # about 225 000 characters

start = time.perf_counter()
out = ""
for c in text:
    out += c.upper()
print(f"character loop   {time.perf_counter() - start:.3f} s")

start = time.perf_counter()
out = text.upper()
print(f"text.upper()     {time.perf_counter() - start:.3f} s")"""),
md("""## 6 · Your turn

1. Change `n` to 100 million in cells 1 and 2. Does the ratio stay the same?
2. Run `python speller.py dictionaries/large texts/lecture.txt` in the terminal, and the C speller from Lab 6 on the same text.
   Compare `TIME IN load` and `TIME IN check`. Which one is the hash table in C, and which one is Python asking a C hash table?
3. Write the rule in your own words: *when does it matter that Python is slow, and what do you do about it?*"""),
]

# ---------------------------------------------------------------------------
# WEEK 9 · a table, three charts and a live API
# ---------------------------------------------------------------------------
WEEK09 = [
md("""# Week 9 · Explore: a table, three charts and a live API

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. This is the week 9 lecture as a notebook: run each cell (`Shift+Enter`), read the output,
change one thing, run it again. Everything is preinstalled in Colab."""),
md("""## 1 · Get: write the data file

In a real job the file arrives by email or from a database. Here we create it, so that the notebook runs anywhere."""),
code("""%%writefile scores.csv
name,section,lab2,lab3,lab4,lab5,lab6,lab7
Ada,A,10,9,8,10,10,10
Alan,A,9,10,7,8,2,9
Grace,A,10,10,10,10,10,10
Linus,A,6,7,5,0,0,3
Margaret,A,10,8,9,10,8,10
Dennis,A,8,9,10,9,10,10
Barbara,B,10,10,9,10,10,10
Ken,B,7,6,8,5,4,10
Katherine,B,10,10,10,9,10,10
Guido,B,5,8,6,7,2,10
Radia,B,9,9,10,10,10,9
Tim,B,0,4,6,0,0,0"""),
md("""## 2 · Load and look"""),
code("""import pandas as pd

df = pd.read_csv("scores.csv")
df.head()"""),
code("""df.describe().round(2)"""),
md("""## 3 · Ask questions

Change the condition and run again: who scored 10 on every lab from 5 to 7? Who is in section B and below 5 on Lab 6?"""),
code("""df[df["lab6"] < 5]"""),
code("""labs = ["lab2", "lab3", "lab4", "lab5", "lab6", "lab7"]
df["total"] = df[labs].sum(axis=1)
df["missing"] = (df[labs] == 0).sum(axis=1)
df.sort_values("total", ascending=False)[["name", "section", "total", "missing"]]"""),
code("""df.groupby("section")[labs].mean().round(2)"""),
md("""## 4 · Show"""),
code("""import matplotlib.pyplot as plt

means = df[labs].mean()
plt.plot(labs, means, marker="o")
plt.title("Class average by lab"); plt.xlabel("lab"); plt.ylabel("mean score (out of 10)")
plt.ylim(0, 10); plt.grid(alpha=0.3)
plt.show()"""),
code("""ordered = df.sort_values("total")
colors = ["tab:red" if t < 30 else "tab:blue" for t in ordered["total"]]
plt.barh(ordered["name"], ordered["total"], color=colors)
plt.axvline(df["total"].mean(), linestyle="--", color="gray", label="class mean")
plt.xlabel("total of six labs (out of 60)"); plt.title("Who needs a conversation?"); plt.legend()
plt.show()"""),
code("""plt.scatter(df["lab5"], df["lab6"], s=80, alpha=0.7)
plt.xlabel("Lab 5 · pointers"); plt.ylabel("Lab 6 · hash table")
plt.title(f"Correlation: {df['lab5'].corr(df['lab6']):.2f}")
plt.show()"""),
md("""## 5 · Live data from a web API

Open-Meteo needs no key. The cell asks for three days of hourly temperature for Elazığ, makes a table and draws it.
Change the latitude and longitude to your home town."""),
code("""import requests

params = {"latitude": 38.67, "longitude": 39.22, "hourly": "temperature_2m", "forecast_days": 3, "timezone": "Europe/Istanbul"}
response = requests.get("https://api.open-meteo.com/v1/forecast", params=params, timeout=10)
print(response.status_code)

weather = pd.DataFrame(response.json()["hourly"])
weather["time"] = pd.to_datetime(weather["time"])
weather.head()"""),
code("""plt.plot(weather["time"], weather["temperature_2m"])
plt.title("Elazığ · temperature, next 72 hours"); plt.ylabel("°C"); plt.xticks(rotation=30)
plt.show()"""),
md("""## 6 · Your turn

1. Add a column `improved` that is `True` when `lab7` is greater than `lab6`. How many students improved? (`df["improved"].sum()`)
2. Draw a histogram of the totals: `plt.hist(df["total"], bins=6)`. What does its shape tell you about the class?
3. Ask the API for `wind_speed_10m` as well (`"hourly": "temperature_2m,wind_speed_10m"`) and plot both. Do they move together?
4. Find one free API in the [public-apis list](https://github.com/public-apis/public-apis) that could feed your semester project, and make one request to it."""),
]

# ---------------------------------------------------------------------------
# LAB 8 · the size suggester as a picture, and with scikit-learn
# ---------------------------------------------------------------------------
LAB08 = [
md("""# Lab 8 · Explore: see the customers, then let a library do it

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. Ten minutes. In the lab you wrote nearest neighbor by hand.
Here you *see* why it works, and then do the same in three lines with scikit-learn, the library companies use.

> Where to run it: in your codespace (`customers.csv` and `test.csv` are right there), or in Colab after uploading those two files."""),
md("""## 1 · Look at the examples

Each dot is an earlier customer. Similar people sit close together, and the sizes form three groups."""),
code("""import pandas as pd
import matplotlib.pyplot as plt

customers = pd.read_csv("customers.csv")
test = pd.read_csv("test.csv")

colors = {"S": "tab:green", "M": "tab:blue", "L": "tab:red"}
for size, group in customers.groupby("size"):
    plt.scatter(group["height"], group["weight"], color=colors[size], s=90, label=size)
plt.scatter([171], [67], color="black", marker="*", s=250, label="new customer")
plt.xlabel("height (cm)"); plt.ylabel("weight (kg)"); plt.legend()
plt.show()"""),
md("""The star is 171 cm and 67 kg. Its nearest dot is blue, so the suggestion is **M**. That is all your `classify` does."""),
md("""## 2 · The same thing with scikit-learn

`fit` is the learning step (here: remember the examples). `predict` answers for new people. `score` is your `evaluate.py`."""),
code("""from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=1, metric="manhattan")     # manhattan = |Δheight| + |Δweight|, your distance
model.fit(customers[["height", "weight"]], customers["size"])

print(model.predict(pd.DataFrame({"height": [171, 160, 186], "weight": [67, 52, 92]})))
print("accuracy on test.csv:", model.score(test[["height", "weight"]], test["size"]))"""),
md("""## 3 · Ask three neighbors instead of one

One neighbor can be an unusual customer. Asking the three nearest and taking the majority is steadier. Does the accuracy change?"""),
code("""for k in (1, 3, 5):
    model = KNeighborsClassifier(n_neighbors=k, metric="manhattan")
    model.fit(customers[["height", "weight"]], customers["size"])
    print(f"k = {k}: accuracy {model.score(test[['height', 'weight']], test['size']):.0%}")"""),
md("""## 4 · Your turn

1. Which test customer does the model get wrong? Print `test[model.predict(test[["height", "weight"]]) != test["size"]]`. Look at the picture: is the mistake surprising?
2. Add yourself to the picture (change the star). What size does the model suggest? Is it right?
3. The shop has examples of adults only. What would the model say for a child of 120 cm and 25 kg? Why can you not trust that answer?"""),
]

# ---------------------------------------------------------------------------
# WEEK 11 · the same questions in SQL and in pandas
# ---------------------------------------------------------------------------
WEEK11 = [
md("""# Week 11 · Explore: the same questions in SQL and in pandas

**Introduction to Computer Science (YMT113)** · Fall 2026

Nothing here is graded. On the week page you ran SQL in the browser. Here you run it from Python, and compare each query
with the pandas way from week 9. Same question, two languages."""),
md("""## 1 · Build the database

The cell writes `music.sql`, the next one runs it. `sqlite3` is part of Python."""),
code("""%%writefile music.sql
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
"""),
code("""import sqlite3
import pandas as pd

db = sqlite3.connect("music.db")
db.executescript(open("music.sql", encoding="utf-8").read())
pd.read_sql("SELECT * FROM artists", db)"""),
md("""## 2 · Filter and sort

`pd.read_sql(query, db)` sends the query to the database and returns the answer as a DataFrame."""),
code("""pd.read_sql("SELECT title, plays FROM songs WHERE genre = 'pop' ORDER BY plays DESC LIMIT 3", db)"""),
md("""The same in pandas: load the whole table, then filter and sort in Python."""),
code("""songs = pd.read_sql("SELECT * FROM songs", db)
songs[songs["genre"] == "pop"].sort_values("plays", ascending=False)[["title", "plays"]].head(3)"""),
md("""## 3 · Group"""),
code("""pd.read_sql("SELECT genre, COUNT(*) AS songs, SUM(plays) AS total_plays FROM songs GROUP BY genre ORDER BY total_plays DESC", db)"""),
code("""songs.groupby("genre")["plays"].agg(["count", "sum"]).sort_values("sum", ascending=False)"""),
md("""## 4 · Join, and a chart"""),
code("""top = pd.read_sql(\"\"\"
    SELECT artists.name, SUM(songs.plays) AS total_plays
    FROM songs JOIN artists ON songs.artist_id = artists.id
    GROUP BY artists.name ORDER BY total_plays DESC
\"\"\", db)
top"""),
code("""import matplotlib.pyplot as plt

plt.barh(top["name"][::-1], top["total_plays"][::-1])
plt.xlabel("total plays"); plt.title("Most played artists")
plt.show()"""),
md("""## 5 · A placeholder

The value goes in separately, through `?`. Change `"rock"` and run again."""),
code("""pd.read_sql("SELECT title, plays FROM songs WHERE genre = ? ORDER BY plays DESC", db, params=("rock",))"""),
md("""## 6 · Your turn

1. Which artist has the longest song? (`JOIN`, `ORDER BY seconds DESC LIMIT 1`.)
2. The average song length per country.
3. When would you use SQL, and when pandas? Hint: where does the data live, and how big is it?"""),
]

# notebooks that call a live web API: executed locally only, published with their saved outputs
NEEDS_NETWORK = {"week-09-data"}

NOTEBOOKS = {
    "week-02-bits": (ROOT / "notebooks" / "week-02-bits.ipynb", WEEK02),
    "week-09-data": (ROOT / "notebooks" / "week-09-data.ipynb", WEEK09),
    "week-11-sql": (ROOT / "notebooks" / "week-11-sql.ipynb", WEEK11),
    "lab02": (ROOT / "labs" / "templates" / "lab02" / "lab02.ipynb", LAB02),
    "lab03": (ROOT / "labs" / "templates" / "lab03" / "lab03.ipynb", LAB03),
    "lab04": (ROOT / "labs" / "templates" / "lab04" / "lab04.ipynb", LAB04),
    "lab05": (ROOT / "labs" / "templates" / "lab05" / "lab05.ipynb", LAB05),
    "lab06": (ROOT / "labs" / "templates" / "lab06" / "lab06.ipynb", LAB06),
    "lab07": (ROOT / "labs" / "templates" / "lab07" / "lab07.ipynb", LAB07),
    "lab08": (ROOT / "labs" / "templates" / "lab08" / "lab08.ipynb", LAB08),
}


def build(path, cells, force=False):
    if path.exists() and not force:
        print(f"· {path.relative_to(ROOT)} exists, kept")
        return
    nb = new_notebook(cells=cells, metadata={
        "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
        "language_info": {"name": "python"},
        "colab": {"name": path.name, "toc_visible": True},
    })
    path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, path)
    print(f"✓ {path.relative_to(ROOT)} written")


def execute(path):
    """Execute in a temporary directory so that C cells (%%writefile) never touch the starter files."""
    import tempfile
    from nbclient import NotebookClient
    nb = nbformat.read(path, as_version=4)
    with tempfile.TemporaryDirectory() as tmp:
        import shutil
        for extra in ("images", "dictionaries", "texts"):
            d = path.parent / extra
            if d.exists():
                shutil.copytree(d, Path(tmp) / extra)
        for data in path.parent.glob("*.csv"):
            shutil.copy(data, tmp)
        client = NotebookClient(nb, timeout=300, kernel_name="python3", allow_errors=True,
                                skip_cells_with_tag=SKIP_TAG, resources={"metadata": {"path": tmp}})
        client.execute()
    errs = [o for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", []) if o.get("output_type") == "error"]
    print(f"✓ {path.name} executed ({len(errs)} error cells)")
    return nb


CSS = """<style>
  body{background:#fff !important;margin:0}
  .jp-Notebook{padding:16px 20px !important;max-width:100% !important}
  .jp-Cell{padding:0 !important}
  .jp-InputArea-editor{border-radius:10px;border:1px solid #dfe0d9}
  .jp-RenderedHTMLCommon{font-family:"Instrument Sans",system-ui,sans-serif;color:#101418}
  .jp-RenderedHTMLCommon table{font-size:13px}
</style></head>"""


def to_html(name, path, nb=None):
    from nbconvert import HTMLExporter
    exp = HTMLExporter(template_name="lab")
    exp.exclude_input_prompt = True
    exp.exclude_output_prompt = True
    body, _ = exp.from_notebook_node(nb) if nb is not None else exp.from_filename(str(path))
    body = body.replace("</head>", CSS, 1)
    out = OUT_DIR / f"{name}.html"
    out.write_text(body, encoding="utf-8")
    print(f"✓ {out.relative_to(ROOT)} ({len(body) // 1024} KB)")


def main():
    force = "--force" in sys.argv
    run = "--execute" in sys.argv
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    failed = []
    for name, (path, cells) in NOTEBOOKS.items():
        build(path, cells, force)
        nb = None
        if run and name in NEEDS_NETWORK and os.environ.get("CI"):
            # Calls a live web API: the build server may be throttled or offline, so publish the outputs
            # that were saved into the .ipynb when it was last executed locally.
            nb = nbformat.read(path, as_version=4)
            print(f"· {path.name}: not executed on CI, saved outputs used")
        elif run:
            nb = execute(path)
            if name in NEEDS_NETWORK and not errors_of(nb):
                nbformat.write(nb, path)                      # keep the outputs in the repository
                print(f"✓ {path.name}: outputs saved into the notebook")
        if nb is not None:
            failed += [f"{path.name}: {e}" for e in errors_of(nb)]
        to_html(name, path, nb)
    if failed:
        # never publish a notebook whose output is an error message
        sys.exit("✗ notebooks with error cells (fix, or add the library to scripts/requirements-notebooks.txt):\n  " + "\n  ".join(failed))


def errors_of(nb):
    return [f"{o.get('ename')}: {str(o.get('evalue'))[:120]}" for c in nb.cells if c.cell_type == "code"
            for o in c.get("outputs", []) if o.get("output_type") == "error"]


if __name__ == "__main__":
    main()
