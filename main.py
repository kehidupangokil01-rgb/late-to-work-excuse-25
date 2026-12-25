#!/usr/bin/env python3
"""Late-to-work excuse: mistaken for Dave, conscripted into his standup.

Scene: the badge reader greets the wrong name, the elevator delivers
him to Dave's floor, and Dave's team will not release a stand-in who
has not run their 8:03 standup. The lateness is already spent.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 the elevator called me 'Dave,' took me to his "
    "floor, and his team wouldn't release me until I'd run their "
    "8:03 standup."
)
CAP = 140
PUNCHLINE = "8:03 standup."


def checked_line() -> str:
    """Validate the cap and the final reveal before publishing.

    The joke only works if the mistaken identity (Dave) appears once,
    the precise 8:03 time appears once and lands last, and no stray
    spacing or newline can split the single-line excuse.
    """
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE.encode("utf-8")) <= CAP, "byte length must fit the cap"
    assert "\n" not in LINE, "entry must stay on one line"
    assert "  " not in LINE, "no double spaces in the excuse"
    assert LINE == LINE.strip(), "no padding around the excuse"
    assert LINE.count("'Dave,'") == 1, "the mistaken name appears once"
    assert LINE.count("8:03") == 1, "the precise time appears once"
    assert LINE.endswith(PUNCHLINE), "the standup must land last"
    assert LINE.startswith("Sorry I'm late"), "the excuse must read first"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
