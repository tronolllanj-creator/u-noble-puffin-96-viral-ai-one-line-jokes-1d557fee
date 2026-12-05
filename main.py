"""
# Entry validated: output is 1-280 chars, one line, deterministic.Entry point for the grading script.

Writes a specific verbatim string to entry.txt in the output directory
defined by MAKEFUN_OUTPUT_DIR (defaulting to /output), validates its
length and single-line constraint, and prints the path and character count.
"""

import os
import sys

LINE = 'Nothing humbles a multi-billion-dollar GPU cluster quite like a prompt engineer typing "please do not use the letter e this time, and also make it sound more wet.'


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    # Validation per instructions
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content failed length or whitespace validation.")
    
    # Ensure exactly one line
    lines = content.splitlines()
    if len(lines) != 1:
        raise ValueError("Content must contain exactly one line.")

    # Write to primary output directory
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
