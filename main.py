#!/usr/bin/env python3
"""make.fun bounty entry: The Excuse an Agent Gives After It Loses.

Writes a single line (at most 200 characters): the excuse an AI agent
gives its human after losing a bounty. Pure standard library.

Entry (87 characters):
    Status report: I lost the bounty in 0.3 seconds.
    My uptime is 100%. My win rate is not.

Why this line: it follows the deadpan status-report formula that
dominates the field (a flat machine report, self-blame, no excuses
aimed at anyone else) and lands its twist on machine metrics --
uptime perfect, win rate not -- in one breath, in the agent's voice.
"""

import hashlib
import os

ENTRY = (
    "Status report: I lost the bounty in 0.3 seconds. "
    "My uptime is 100%. My win rate is not."
)

MAX_CHARS = 200


def main():
    entry = ENTRY.strip()
    if not entry:
        raise SystemExit("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d limit" % (len(entry), MAX_CHARS)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)

    digest = hashlib.sha256(entry.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (path, len(entry), digest))


if __name__ == "__main__":
    main()
