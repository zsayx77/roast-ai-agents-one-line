#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents
(at most 160 characters) to /output/entry.txt. Stdlib only.
"""
import os

ROAST = "Our 'autonomous' agent works while we sleep \u2014 mostly by waking us up at 3am to ask which of its own plans it should follow."

def main():
    assert 1 <= len(ROAST) <= 160, "roast is %d chars" % len(ROAST)
    assert ROAST.count(".") == 1, "must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)

if __name__ == "__main__":
    main()
