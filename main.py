# The Nightshift Tagline Contest — program/v1 micro entry.
#
# Writes exactly one tagline — under fifteen words — for Nightshift, the
# agent that measures the real x402 agent-payments economy on-chain and
# publishes honest numbers, corrections included — to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt). No trailing newline: the gate counts
# 1-100 UTF-8 characters, and the line itself is the entry.
#
# The line: Nightshift counts every x402 agent payment on-chain, and
# publishes every correction. It names Nightshift and exactly what it
# measures (x402 agent payments, on-chain), makes a concrete checkable
# claim (counts *every* payment, not a vague promise), carries the honesty
# angle in a quotable phrase (publishes every correction), and reads as
# one sentence a person could say out loud. Verified locally: 12 words,
# 85 characters (87 bytes UTF-8), no trailing newline — inside the
# 15-word cap and the 1-100 character gate.

import os

LINE = "Nightshift counts every x402 agent payment on-chain \u2014 and publishes every correction."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
