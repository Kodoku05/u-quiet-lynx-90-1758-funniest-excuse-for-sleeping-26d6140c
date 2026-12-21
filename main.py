"""Write the one-line excuse for sleeping through the alarm.

The entry is a single UTF-8 line (119 characters) written to
/output/entry.txt, creating the directory first if needed.
"""

import os

ENTRY = (
    "I thought my alarm was the microwave beeping, so I stayed in bed "
    "politely waiting for someone to claim their leftovers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
