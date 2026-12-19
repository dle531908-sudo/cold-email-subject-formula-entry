"""Writes the cold email subject line to entry.txt."""

from os import environ
import pathlib

LINE = "[Company]'s [process]: [current time] or [target time]? Example: Acme's invoice approval: 4 days or 20 minutes?"


def destination():
    root = environ.get("MAKEFUN_OUTPUT_DIR")
    folder = pathlib.Path(root) if root else pathlib.Path(__file__).resolve().parent / "output"
    return folder / "entry.txt"


def main():
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == '__main__':
    main()
