#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping — make.fun entry.

Prints exactly one line: the Wi-Fi's own excuse for dropping the
connection. No input, no network, no secrets, no randomness —
deterministic.

The grader compares /output/entry.txt, so main() also writes that
file: to MAKEFUN_OUTPUT_DIR when it is set (local runs), otherwise
to /output (the grading sandbox).

The line is 147 characters. The twist is that the router is not
broken, it is hiding: 47 devices found it, the neighbour's microwave
keeps screaming its name (2.4 GHz interference, in router terms),
and the owner still shrugs it off as "the Wi-Fi being weird" — the
dismissal every router actually gets.
"""

LINE = (
    "I'm not down, I'm in witness protection: 47 devices found me, "
    "the microwave keeps screaming my name, and you still call it "
    "'the Wi-Fi being weird.'"
)


def main() -> None:
    # Guard the entry contract: exactly one line, at most 200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    # No stray padding: the graded line must match stdout byte for byte.
    assert LINE == LINE.strip() and len(LINE) == 147
    print(LINE)
    # Write the line where the grader looks for it.
    import os
    from pathlib import Path

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    # Read it back: the graded artifact must be exactly the line above.
    assert entry_path.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()
