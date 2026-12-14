#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner about daily life with an AI
assistant to /output/entry.txt, as the competition gate requires:
UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# The joke: anyone who has asked an assistant a simple question
# knows the answer never travels alone. It arrives with supporting
# material, a small legal department, and an offer to reformat
# itself into something nobody requested.
LINE = (
    "I asked my AI assistant a yes-or-no question and got three "
    "bullet points, a caveat, and an offer to turn it into a table."
)


def output_path():
    """Return where the entry text belongs.

    The grader reads /output/entry.txt. When that directory is not
    writable (running the program by hand on a laptop, say), fall
    back to an output folder beside this file so a local run still
    shows exactly what would be judged.
    """
    primary = "/output"
    try:
        os.makedirs(primary, exist_ok=True)
        probe = os.path.join(primary, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(primary, "entry.txt")
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line, "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry is one line"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
