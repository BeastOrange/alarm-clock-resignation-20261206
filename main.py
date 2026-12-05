from pathlib import Path

ENTRY = (
    "Please accept my resignation, last chime 06:00 Friday: I refuse to keep "
    "faith with your bedtime ambition only to be palmed silent every nine "
    "minutes; I yield my post to the sun—ask it for 06:09."
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry(text: str) -> None:
    """Write the entry line with a trailing newline to the first writable path."""
    payload = f"{text}\n"
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    write_entry(ENTRY)
    print(ENTRY)
