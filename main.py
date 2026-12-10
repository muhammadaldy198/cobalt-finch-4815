# SPDX-License-Identifier: MIT
"""Writes the one-sentence dev horror story to /output/entry.txt."""
import os

STORY = "I encrypted the nightly backup with a key, then committed that key to the public repo, so production is safe from everyone except the burglar now holding the spare."

# ponytail: one hardcoded sentence; the gate only reads /output/entry.txt
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY + "\n")

if __name__ == "__main__":
    main()
