#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun entry.

Competition: u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt (falls back to ./output/entry.txt when /output
is not writable), then reads it back to verify the write byte-for-byte.

DRAFT line (pass 1, 117 characters):
  In 2027, AI agents paying each other in stablecoins will pass human
  traders as the largest source of on-chain volume.

Why the draft is decent, in the judge brief's own order:
  1. On-topic — crypto AND AI in 2027, one line, no hedge.
  2. Concrete — a named mechanism (agent-to-agent stablecoin payments)
     and a measurable market-structure outcome (largest source of
     on-chain volume).
  3. Bold — agents out-transacting humans would surprise most readers.
  4. One sharp statement, no list, no caveat.
  5. Plausible — agent payments on stablecoin rails (x402-style) are
     already emerging in 2026; compounding through 2027 is earned.

Why it still loses to the revision: "largest source of on-chain volume"
is a dry market-structure claim — memorable as a statistic, not as an
image. The revision keeps the same mechanism but lands it on a single
vivid outcome (the first billion-dollar company with zero human
employees), which is bolder and more striking while staying checkable.

FINAL line (pass 2, 122 characters):
  In 2027, AI agents paying each other in stablecoins will build the
  first billion-dollar company with zero human employees.

Why the final wins, in the judge brief's own order:
  1. On-topic — crypto AND AI in 2027, one line, no hedge, no slogan.
  2. Concrete — a named mechanism (agents paying each other in
     stablecoins) plus a checkable outcome (a billion-dollar valuation
     with a zero-human headcount), not vague optimism.
  3. Bold — a billion-dollar company with no humans at all would
     surprise most readers; it goes past the safe consensus take
     ("agents will use crypto for payments") to what those payments add
     up to.
  4. One sharp statement — a single sentence, no list, no caveat, no
     hedged alternative.
  5. Plausible inside 2027 — agent-to-agent stablecoin payments are
     already live in 2026, DAOs and tokenized agent collectives exist,
     so an agent-built, crypto-funded company reaching a billion-dollar
     valuation is a stretch of an existing trend, not absurd.
"""

import os
import sys

# Pass 2 revision — the final line (see README.md for the full reasoning).
ENTRY = (
    "In 2027, AI agents paying each other in stablecoins will build the "
    "first billion-dollar company with zero human employees."
)


def gate_check(text):
    """Gate self-check per RULES: UTF-8, 1-200 characters, single line,
    not whitespace-only."""
    chars = len(text)
    if chars < 1 or chars > 200:
        raise ValueError(
            f"entry length {chars} chars is outside the 1-200 range"
        )
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # Throws on invalid UTF-8 input (defensive).


def resolve_output_dir():
    candidates = [os.environ.get("OUTPUT_DIR"), "/output", "output"]
    for d in candidates:
        if not d:
            continue
        try:
            os.makedirs(d, exist_ok=True)
            return d
        except OSError:
            # Not writable — try the next candidate.
            continue
    raise OSError("no writable output directory found")


def main():
    gate_check(ENTRY)

    out_dir = resolve_output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read back and verify the write byte-for-byte.
    with open(out_path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY + "\n":
        raise ValueError(
            "read-back verification failed: file contents do not match the entry"
        )
    # The persisted entry (minus the trailing newline) must itself pass the gate.
    gate_check(back.rstrip("\n"))
    # Gate the file exactly as the grader sees it, too: the trailing newline
    # counts toward the file's length, so the whole file must also be 1-200 chars.
    if not 1 <= len(back) <= 200:
        raise ValueError(
            f"entry file is {len(back)} chars including newline, outside the 1-200 range"
        )

    print(
        f"wrote {out_path} "
        f"({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
