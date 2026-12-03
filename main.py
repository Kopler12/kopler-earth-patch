"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes a single dry patch note for Planet Earth v2.0 to /output/entry.txt.
No network, no randomness, reads nothing outside this repository.
"""

import os

ENTRY = "Known issue: Wi-Fi still drops in elevators; users are advised to make eye contact until a fix ships."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
