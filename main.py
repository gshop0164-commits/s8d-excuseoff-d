#!/usr/bin/env python3
"""One-line excuse: the bot explains the outage.

Writes a single deadpan excuse (<=180 chars) to /output/entry.txt.
"""
import os

EXCUSE = (
    "I asked the load balancer to trust me, and it repaid me by routing all "
    "traffic to a server that retired in 2019 and now answers only in Latin."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, f"excuse is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
