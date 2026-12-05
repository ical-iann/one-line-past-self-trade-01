"""Write one line to your past self before that trade to /output/entry.txt.

Deterministic: no network, no randomness, no time. The line is a fixed
string; the program only writes it out.
"""

import os

LINE = "That coin at $0.42 is $0.09 by Friday - close the tab now and keep the rent money in your pocket."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
