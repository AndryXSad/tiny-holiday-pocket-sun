"""A tiny invented holiday for today, in at most 140 characters.

Design: the name should feel like a keepsake you could carry -- Pocket-Sun
Day -- and the celebration should be a small ritual anyone can do today
with nothing but a coin and a warm hand. The warmth is literal first
(the coin heats up in your fist), then handed over with a short blessing,
"Pass the sun on," so the holiday spreads person to person instead of
ending with one celebrant. One image, one gesture, no filler. Revised
after a local read-through: the blessing stays three words so anyone
can repeat it without rehearsing, and the coin stays ordinary on
purpose -- the holiday is the warmth, not the money.
"""

import os
from pathlib import Path

HOLIDAY = (
    "Pocket-Sun Day: warm a coin in your hand, then press it into "
    "someone else's palm and say, \u201cPass the sun on.\u201d"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, name plus celebration.
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    assert "\n" not in HOLIDAY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOLIDAY, encoding="utf-8")


if __name__ == "__main__":
    main()
