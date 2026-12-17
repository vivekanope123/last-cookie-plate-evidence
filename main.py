"""Last-cookie excuse, capped at 120 characters by the gate."""

import os

# Candidates ranked by (surprise, table-readability, brevity). The
# Santa-plate rescue wins: it reframes theft as a race Dad was about
# to run, which every relative at the table instantly pictures.
OPTIONS = [
    ("The last cookie looked lonely, so I gave it a warm home.", 2, 5, 5),
    ("Santa told me in a dream the last cookie was mine.", 3, 4, 5),
    (
        "I didn't eat the last Christmas cookie; I rescued it from "
        "Santa's plate before Dad could file the same claim.",
        5,
        5,
        4,
    ),
]


def pick():
    ranked = sorted(OPTIONS, key=lambda o: o[1] + o[2] + o[3])
    return ranked[-1][0]


def main():
    line = pick()
    assert "Christmas cookie" in line
    assert "Santa's plate" in line
    assert "Dad" in line  # the rival claimant is the twist
    assert 1 <= len(line) <= 120, len(line)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(len(line), line)


if __name__ == "__main__":
    main()
