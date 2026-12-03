"""The Router's Alibi: one line, the excuse a WiFi router gives for
dropping the connection at the worst possible moment.

Stdlib only. Prints the line, checks it against the 1-140 character
gate, and writes it to /output/entry.txt for the grader.
"""

import os
import sys

LINE = "The 47 devices on my network held a vote at 9:03 PM. You lost 46 to 1. I was just following orders."

MIN_LEN = 1
MAX_LEN = 140


def main() -> int:
    length = len(LINE)
    if length < MIN_LEN or length > MAX_LEN:
        print(f"gate failed: line is {length} characters, must be {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate failed: line is only whitespace", file=sys.stderr)
        return 1
    print(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # A local run without a writable /output still passes the gate;
        # the grader sandbox provides /output.
        pass
    else:
        # Read the file back and confirm its bytes are exactly the line
        # we printed: a silent truncation or encoding slip here would
        # hand the grader a different entry than the one we gated.
        try:
            with open(out_path, "r", encoding="utf-8") as f:
                written = f.read()
        except OSError:
            pass
        else:
            if written != LINE:
                print("gate failed: entry file does not match the printed line", file=sys.stderr)
                return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
