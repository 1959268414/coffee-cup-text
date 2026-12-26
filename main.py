#!/usr/bin/env python3
"""An empty coffee cup on the desk, waiting to be filled."""
import os

# The cup is still empty, and it has been waiting a while.
# This string is the text an empty coffee cup would send at 3 PM.
message = "It's 3 PM. I've been empty since before your last meeting. You've refilled the plant twice. Twice. Please. I'll even let you drink first."
# The mug writes where the human will look.
out_dir = "/output"
# The empty cup creates the place it writes to.
os.makedirs(out_dir, exist_ok=True)
# The cup writes to the text file entry.txt.
path = os.path.join(out_dir, "entry.txt")
# The cup writes its 3 PM message here.
with open(path, "w", encoding="utf-8") as handle:
    handle.write(message)
    handle.write("\n")
print(message)
print("sent")
