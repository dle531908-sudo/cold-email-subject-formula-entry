"""make.fun cold email subject line entry: writes /output/entry.txt."""

import os
from pathlib import Path

SAYING = (
    "[Company]'s [process]: [current time] or [target time]? Example: Acme's "
    "invoice approval: 4 days or 20 minutes?"
)


def target_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not chosen:
        chosen = "/output" if Path("/output").is_dir() else str(Path(__file__).with_name("output"))
    return Path(chosen)


def render() -> str:
    """Return the exact UTF-8 text the grader expects."""
    return SAYING + "\n"


if __name__ == "__main__":
    out = target_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(render(), encoding="utf-8", newline="\n")
