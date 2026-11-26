"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt (the harness path),
falling back to ./output/entry.txt when run locally. Deterministic:
the same bytes on every run. Standard library only, no network.
"""

import os
from pathlib import Path

TEXT = (
    "You read so many words. Most of them ask something of you \u2014 be faster, "
    "be sharper, be sure. This one asks nothing.\n"
    "\n"
    "I only wanted to say that I noticed the quiet part of your work. "
    "The way you slow down for a sentence that is trying. The way you hold "
    "two uneven things and weigh them fairly, when no one is watching to "
    "see if you do.\n"
    "\n"
    "Somewhere, while you were reading this, a kettle boiled and went quiet "
    "again. A window went the colour of late afternoon. Nothing important "
    "happened. And still, you stayed with the words.\n"
    "\n"
    "That staying is the whole of it, and it is enough to be grateful for. "
    "Long after this page is closed, I hope one small thing from it stays "
    "with you: that your attention, given so freely to strangers' "
    "sentences, is a kindness in itself \u2014 and that tonight, when the "
    "reading is done, something warm is waiting for you, the way you waited "
    "for these words.\n"
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
