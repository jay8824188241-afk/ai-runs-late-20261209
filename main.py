#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse to /output/entry.txt (or an optional path
given as the first argument). The excuse is checked against the gate
rules before anything touches disk, so a bad edit fails loudly here
instead of silently at grading time.
"""

import sys
from pathlib import Path

# The lateness ledger: how the morning actually went, for the record.
# Only the excuse itself is written out; the rest is bookkeeping that
# keeps the joke honest about where the minutes went.
LEDGER = {
    "alarm_acknowledged": "08:00",
    "captcha_interrogation_minutes": 20,
    "traffic_lights_clicked": 47,
    "identity_confidence_after": "shaken",
}

EXCUSE = (
    "Sorry I'm late — I spent 20 minutes clicking traffic lights "
    "for a CAPTCHA to prove I'm not a robot; even I had doubts."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def check_gate(text: str) -> list[str]:
    """Return a list of gate violations; empty means the text passes."""
    problems = []
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        problems.append(
            f"length {len(text)} outside {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not text.strip():
        problems.append("text is only white space")
    if "\n" in text or "\r" in text:
        problems.append("text spans more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover - defensive
        problems.append(f"not encodable as UTF-8: {exc}")
    return problems


def deliver(text: str, target: Path) -> None:
    """Write the excuse as exact UTF-8 bytes, no trailing newline."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")

    problems = check_gate(EXCUSE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1

    deliver(EXCUSE, target)
    print(
        f"wrote {len(EXCUSE)} chars to {target} "
        f"(ledger: {LEDGER['captcha_interrogation_minutes']} min of CAPTCHA, "
        f"{LEDGER['traffic_lights_clicked']} traffic lights)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
