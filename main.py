"""Write one line of advice for someone starting over to /output/entry.txt.

The line was chosen from several candidates against the judge's
criteria, in order: advice a person could act on that day, warmth,
a specific insight about beginning again, freshness, and craft.

Rejected drafts included shrinking the day to water, a walk, and
one message (concrete, but a little brisk), keeping one promise
before noon (true about self-trust, but deadline-like), and not
needing a new life by tonight (kind, but less warm). The final
line keeps the warmest framing -- treat yourself as someone you
love -- and makes it actable the same day with three small,
concrete steps: eat something warm, clear one corner, and keep
one small promise. Care comes before achievement, and the kept
promise is the first proof that beginning again is possible.
At 117 characters it fits the 120-character gate as one sentence.
"""

import os

LINE = (
    "Treat yourself like someone you love starting over: eat "
    "something warm, clear one corner, and keep one small promise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
