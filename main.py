"""Write one line to your past self before that trade to /output/entry.txt.

Deterministic: no network, no randomness, no time. The line is a fixed
string; the program only writes it out.
"""

import os

LINE = "Don't buy it - in three hours it dumps 40% and you spend the next month explaining the chart to yourself at 3 a.m."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
