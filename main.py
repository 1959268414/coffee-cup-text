#!/usr/bin/env python3
"""One line: what an empty coffee cup would text you at 3 PM."""
import os

# The cup has been empty since 10:14; everything since was just vibes.
line = (
    "Hey. I'm empty. I've been empty since 10:14. "
    "Everything you've done since then was just vibes."
)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
