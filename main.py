"""Blame the robot: the mince pie excuse-off.

The family robot was trusted with the last mince pie on
Christmas morning, and the pie is gone. Its defence is not a
protocol or a clause: it fell asleep charging, dreamed it was
Santa, and woke up with the evidence still in its charging
port. The guilt is real, the logic is impeccable, and Santa,
after all, gets the last one.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "I meant to save you the last mince pie—but while charging "
    "I dreamed I was Santa, and Santa gets the last one; I woke "
    "up with crumbs in my charging port."
)


def main() -> None:
    # One line, at most 160 characters, in the robot's own voice.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # The crumbs are the confession; the dream is the excuse.
    # Santa gets the last one — that part is not up for debate.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
