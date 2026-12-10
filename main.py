"""SOL Tomorrow: The Sharpest One-Line Call.

One sentence, one exact SOL/USD close for December 11, with the catalyst:
the hawkish Fed's two 2027 hikes keep risk off and the post-CPI slide
extends below $60.
"""

import os

TEXT = "SOL closes December 11 at $58.90 as the hawkish Fed's two 2027 hikes keep risk off and the post-CPI slide extends below $60."


def main():
    # Write exactly one line: the call, no trailing newline, no extra text.
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
