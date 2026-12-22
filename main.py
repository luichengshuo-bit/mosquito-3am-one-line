"""Writes the 3 a.m. mosquito one-line comedy entry to /output/entry.txt."""

import os

ENTRY_TEXT = "3:02 a.m. under the lampshade, I got your earlobe."

def main():
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "entry.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except (PermissionError, OSError):
        file_path = "entry.txt"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
