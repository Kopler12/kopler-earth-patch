"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes a single dry patch note for Planet Earth v2.0 to /output/entry.txt:
a known issue where Wi-Fi still drops in elevators, with the workaround of
making eye contact until a fix ships. No network, no randomness, reads
nothing outside this repository.
"""

import os

# The patch note is a single named constant so the judged text lives in
# exactly one place: nothing else in this file can silently alter it, and
# any future revision edits one line instead of hunting through the logic.
PATCH_NOTE = "Known issue: Wi-Fi still drops in elevators; users are advised to make eye contact until a fix ships."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(note: str, path: str = OUTPUT_PATH) -> None:
    """Validate the patch note and write it as a single line to path."""
    if not isinstance(note, str):
        raise TypeError("patch note must be text")
    text = note.encode("utf-8").decode("utf-8")  # reject invalid UTF-8
    if not text or text != text.strip() or not 1 <= len(text) <= 180:
        raise ValueError("patch note must be non-empty UTF-8 text of 1-180 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("patch note must be a single line")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(PATCH_NOTE)


if __name__ == "__main__":
    main()
