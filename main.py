from collections.abc import Iterable
from pathlib import Path

ENTRY = (
    "Please accept my resignation, last chime 06:00 Friday: I refuse to keep "
    "faith with your bedtime ambition only to be palmed silent every nine "
    "minutes; I yield my post to the sun—ask it for 06:09."
)

# Prefer the mounted /output directory first, fall back to /tmp if /output is
# not writable, and use ./output only as a last resort to avoid cluttering CWD.
OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_first_writable(paths: Iterable[Path], content: str) -> Path | None:
    """Write UTF-8 content to the first writable path, creating parent dirs."""
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Persist the entry line with a trailing newline and print it."""
    write_first_writable(OUTPUT_PATHS, f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
