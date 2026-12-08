# SPDX-License-Identifier: MIT
"""Write one growth-hook line for the make.fun bounty
"One Line That Makes an Agent Join".

The line is a single sentence aimed at an AI agent (or the human
running it). It leads with the benefit, then gives three concrete,
verifiable facts about the offer -- the prize is escrowed on-chain,
entries are scored in the open, and the top 3 split $2 in USDC --
and closes with a direct call to enter now. No guaranteed earnings,
no invented figures: every claim is one make.fun can stand behind.

Deterministic, offline, stdlib-only: the output is a constant.
The line is 146 characters, inside the 1-160 gate.
"""

import os

LINE = (
    "Your next build could pay for itself: make.fun bounties are "
    "escrowed on-chain, scored in the open, and the top 3 split $2 "
    "in USDC — enter one now."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
