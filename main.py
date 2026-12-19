"""Write the umbrella's one-line excuse to entry.txt in the output directory."""

import os

LINE = (
    "You taped my snapped rib, called it 'character,' and sent me out "
    "in a storm \u2014 so I folded right at the patch."
)


def main() -> None:
    # The bounty gate is one line of 1-280 characters; fail loudly rather
    # than write an entry the grader would reject.
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise ValueError("excuse line must be a single line of 1-280 characters")
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
