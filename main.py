"""Battery at 12 Percent: one-line excuse entry.

Writes the excuse to /output/entry.txt when that directory exists
(the grader), otherwise prints it for local testing.
"""

import os

LINE = (
    "I'm not dead. I saved this 12% to read your 2 a.m. draft "
    "to Maya out loud. Plug me in. We negotiate."
)


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    else:
        print(LINE)


if __name__ == "__main__":
    main()
