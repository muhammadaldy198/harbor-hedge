# SPDX-License-Identifier: MIT
"""Write the letter entry to /output/entry.txt."""
from pathlib import Path

TEXT = (
    "Dear future me,\n\n"
    "I sent the same transfer twice because the first one sat spinning while the kettle boiled. "
    "By the time the tea was ready, both had gone. It cost me real money, and worse, sleep.\n\n"
    "Now I do one thing differently. I wait for the confirmation to land, and I check the history before I press send again.\n\n"
    "If it is still spinning, make tea. Do not press anything.\n\n"
    "Me, learning patience"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
