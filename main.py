"""Entry for the make.fun bounty:
"The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You".

Writes one funny English line (<= 200 characters), spoken in the alarm
clock's own voice, to /output/entry.txt and prints it to stdout.
"""

import os

LINE = (
    "I rang at 7:00 sharp; you folded me into a dream where you were "
    "defusing me, cut the red wire, and heroically slept in."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # /output not writable: fall back to stdout only.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
