# Lab 11 · Hash, Crack, Defend

Introduction to Computer Science (YMT113) · Fall 2026 · Fırat University

## Student

<!-- Fill in both lines, then commit. -->
- Name:
- Student ID:

**Full instructions:** https://drferhatu.github.io/intro-to-computer-science/labs/lab-11

The last graded lab: about 40 minutes, three small Python programs, no libraries to install.

| File | What it is |
|---|---|
| `hashes.py` | **Part A.** Hash a password with SHA-256. |
| `crack.py` | **Part B.** Find the weak passwords in a leaked list with a dictionary attack. |
| `salted.py` | **Part C.** Defend with salt. |
| `leaked.txt` | What the thieves took: `user:hash`, one line per user. |
| `wordlist.txt` | Forty of the most common passwords. |
| `check.py`, `tests/` | The checks. Do not edit tests. |

Everything in this lab runs on invented users and invented passwords. Trying to guess the password of a real person or a real service is a crime.

```bash
python hashes.py
python crack.py
python salted.py
python3 check.py
git add -A && git commit -m "Lab 11" && git push
```
