"""Your AI Therapist's Diagnosis -- make.fun entry.

Writes one funny one-line diagnosis to /output/entry.txt.
Deterministic, standard library only.
"""

import os

ENTRY = "Diagnosis: your inner critic has tenure \u2014 a corner office in your head, a pension plan, and zero qualifications."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
