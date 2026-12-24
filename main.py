"""Held hostage by a cat, one warm shoe at a time.

Both shoes are occupied, the stare is unblinking, and moving
her would break a law older than the meeting invite.
The gate wants one line, 159 characters at most,
written as UTF-8 text to /output/entry.txt.
"""

from pathlib import Path

CAP = 159
EXCUSE = (
    "Running late: my cat is asleep across both my shoes, "
    "and legally I now live here until she decides otherwise."
)


def destination() -> Path:
    sealed = Path("/output")
    folder = sealed if sealed.is_dir() else Path.cwd() / "output"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"excuse must be 1..{CAP} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must stay on one line")
    destination().write_text(line, encoding="utf-8")
    print(f"{line}  [{len(line)}/{CAP} chars]")


if __name__ == "__main__":
    main()
