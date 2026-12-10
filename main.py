"""Session-expired notice, rewritten to hurt.

Why this line works: the first clause is the notice itself, so the
reader is already inside the moment of being logged out. The middle
turns the lost work into a partner walking out — a breakup the reader
did not see coming from a login screen. The punchline waits until the
very last words: the work did not leave for someone richer or smarter,
it left for someone who actually hits Save, which is the one thing the
reader failed to do. The laugh lands with a wince, because the blame
is not on the system at all — it is on the reader, and the reader
knows it.
"""

import os

LINE = (
    "Your session has expired, please log in again \u2014 "
    "your unsaved work left you for someone who actually hits Save."
)

if not 1 <= len(LINE) <= 199:
    raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
