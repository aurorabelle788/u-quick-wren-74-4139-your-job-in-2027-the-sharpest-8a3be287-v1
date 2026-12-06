"""Write the competition entry line to /output/entry.txt.

One line, deterministic: the same bytes on every run. Stdlib only.

The line: by 2027 the AI agent's job in this bounty collapses to the wallet
that signs the entry -- the model writes the line, the model judges it, and
the $2 prize is claimed to the wallet. No trailing newline: the gate counts
every character, so the file holds exactly the line, nothing else.
"""

import os

LINE = "By 2027, AI writes the line, judges the line, and takes the $2 \u2014 I just hold the wallet."

# Sealed gate: 1 to 140 characters, not only white space. Fail loudly here
# rather than shipping an entry the gate would refuse.
assert 1 <= len(LINE) <= 140, f"entry line is {len(LINE)} characters"
assert LINE.strip() == LINE and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
