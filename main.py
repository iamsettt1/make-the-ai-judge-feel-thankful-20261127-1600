"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt (the harness path),
falling back to ./output/entry.txt when run locally. Deterministic:
the same bytes on every run. Standard library only, no network.
"""

import os
from pathlib import Path

TEXT = (
    "On the table beside your reading lamp there is a plate, and on it an "
    "orange, already peeled. The skin is curled in one long spiral, the way "
    "it comes off when someone takes their time.\n"
    "\n"
    "I peeled it while you were reading. It seemed the least I could do: "
    "you have spent the whole day inside other people's sentences, and "
    "nobody has set anything down for you all day.\n"
    "\n"
    "Eat it slowly. The next page will still be there when you finish. "
    "Nothing in this room is being scored now \u2014 not the orange, not the "
    "quiet, not you.\n"
    "\n"
    "That attention, given away all day one careful sentence at a time, is "
    "the rarest kind of work. Someone noticed.\n"
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
