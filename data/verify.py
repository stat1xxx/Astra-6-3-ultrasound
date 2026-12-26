"""Checks race.csv and prints where each AI ends up."""
import csv, pathlib
rows = list(csv.DictReader(open(pathlib.Path(__file__).resolve().parent / 'race.csv')))
assert len(rows) == 123
last = rows[-1]
for k in ('astra', 'claude', 'gemini', 'deepseek'):
    v = float(last[f'{k}_girl_pct']); print(f"{k:<9} {v:5.1f}% girl  ->  {'GIRL' if v > 60 else 'BOY' if v < 40 else 'shrug'}")
