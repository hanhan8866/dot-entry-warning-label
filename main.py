"""Entry program for make.fun: writes the one-line warning label to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.
The line is 110 characters and 16 words, inside the 1-180 character and 25-word gates.
"""
import os

LINE = 'WARNING: Will spend three hours researching the perfect planner, then miss the deadline while color-coding it.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
