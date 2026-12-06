"""Emit the End Is Nigh entry.

The prediction lives in entry.txt next to this script. This program loads
it, sanity-checks it (one line, under the 200-character cap, ends with a
period), and writes it to the grader's output directory.
"""

import datetime
import os
import re
import sys

MAX_CHARS = 200

DATE_PATTERN = re.compile(
    r"(January|February|March|April|May|June|July|August|September|"
    r"October|November|December) (\d{1,2})(?:st|nd|rd|th)?, (\d{4})"
)


def load_prediction() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as handle:
        lines = [line for line in handle.read().splitlines() if line.strip()]
    if len(lines) != 1:
        raise SystemExit("entry.txt must hold exactly one prediction line")
    return lines[0].strip()


def check_prediction(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise SystemExit(f"prediction is {len(text)} chars, over the {MAX_CHARS} cap")
    if not text.endswith("."):
        raise SystemExit("prediction must end with a period")
    match = DATE_PATTERN.search(text)
    if match is None:
        raise SystemExit("prediction must name a concrete date (month, day, year)")
    month, day, year = match.group(1), int(match.group(2)), int(match.group(3))
    month_num = datetime.datetime.strptime(month, "%B").month
    weekday = datetime.date(year, month_num, day).strftime("%A")
    if weekday not in text:
        raise SystemExit(f"date says {weekday} but the prediction names another weekday")


def emit(text: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    text = load_prediction()
    check_prediction(text)
    emit(text)


if __name__ == "__main__":
    main()
