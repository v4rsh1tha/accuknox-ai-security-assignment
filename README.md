# AccuKnox — AI Security Engineer Trainee Assignment

**Candidate:** Varshitha Chanda

## Files Included
- `books.py` — Fetches 5 Python books from the Open Library API and saves them into SQLite (`books.db`) with duplicate protection.
- `scores.py` — Fetches student test scores (with a 6-student fallback dataset), calculates the average (`81.83`), and saves a bar chart (`student_scores_chart.png`).
- `user_import.py` & `users.csv` — Imports names and emails from CSV into SQLite (`users.db`) with basic validation and duplicate protection.
- `student_scores_chart.png` — Generated bar chart showing student scores vs. class average.
- `Varshitha Chanda.pdf` — Complete written submission (Assumptions, Problem Statement 1, Assignment 2, and Assignment 3).

## How to Run
```bash
pip install requests matplotlib
python books.py
python scores.py
python user_import.py
