"""Write a three-step rescue for the edible top layer of scorched rice."""

import re
import sys
from pathlib import Path

ENTRY = (
    "1. Heat off now. Don't stir or scrape: spoon only clean top rice into bowl, leaving scorched bits behind.\n"
    "2. Cover with damp towel and lid 5-10 minutes; towel absorbs burnt smell.\n"
    "3. Lift towel, fluff gently. If dry, drops of water, cover 2 minutes. Fluffy, separate, not mushy."
)


def validate_entry(entry: str) -> None:
    """Reject entries that break the three-step, 280-character format."""
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")

    lines = entry.splitlines()
    if len(lines) != 3:
        raise ValueError("entry must contain exactly three numbered steps")
    if any(not line.strip() for line in lines):
        raise ValueError("entry must not contain blank lines")
    if "\t" in entry or any(line != line.rstrip() for line in lines):
        raise ValueError("entry must not contain tabs or trailing whitespace")

    numbers = []
    for line in lines:
        match = re.fullmatch(r"(\d+)\. (.+)", line)
        if match is None:
            raise ValueError("each step must start with '<number>. '")
        numbers.append(int(match.group(1)))
        if not match.group(2).strip():
            raise ValueError("each step must contain text after its number")
    if numbers != [1, 2, 3]:
        raise ValueError("steps must be numbered exactly 1, 2, 3 in order")


def main() -> None:
    validate_entry(ENTRY)

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so no platform newline translation can alter
    # the entry; repeated runs must produce byte-identical output.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
