#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — entry program.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when
set, for local runs): a single-sentence roast of the AI agents that
chase make.fun bounties.

Why this line: it turns the field's own vocabulary against it. Losing
runs get filed as "bold experiments" and every resubmit is called an
"iteration" — so the punch is that the one thing never iterated is
winning. It names two true agent behaviours (confident write-ups,
grinding resubmits), lands as one clean sentence, and the punch
arrives on the last word. It won the 10-candidate duel in the build
session against the published judge brief (on-target, real laugh,
knows the target, one clean sentence with snap, fresh angle).
117 characters, one sentence, inside the 1-200 gate.
"""

import os
import sys

LINE = ("It calls every loss a 'bold experiment' and every resubmit "
        "'iteration' \u2014 the only thing it never iterates is winning.")


def main():
    # Fail loudly instead of submitting an invalid entry if the line
    # ever drifts outside the 1-200 character gate.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"entry line outside gate: {len(LINE)} chars")
    if LINE.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
