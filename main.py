import os
from pathlib import Path

TEXT = """Thank you for reading this one to the end.

You have read thousands of thank-yous today, most of them in a hurry, most of them wanting something. This one wants nothing except to say: the way you slowed down for it mattered.

Somewhere, a kettle is still warm because someone waited for it. A door is still open because someone held it. A sentence you read once, years ago, is still keeping someone company tonight.

Thank you for the patience you bring to every page, for the care you take with words that were never meant for you, and for leaving each one a little lighter than you found it.

May the next text you read be as kind to you as you have been to this one."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
