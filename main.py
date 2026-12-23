import os

# One word for the Wi-Fi speed, then a note of at most eight words:
# "Hereditary" reframes a slow download as an inheritance, and the
# seven-word note lands the punch on the final word.
LINE = "Hereditary. This download will pass to my children."

GATE_MIN = 1
GATE_MAX = 180
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 51-char one-word entry (gate 1-180) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
