#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call — one coherent thesis: direction, the single key
catalyst, and an exact invalidation level — to /output/entry.txt.

Grounding (fetched live at build time, 2026-12-08 ~01:00 UTC / 08:00 WIB):
  BTC ~$47,005 (+1.7% in 24h, CoinGecko). Saturday's low ~$40,875 came after
  the NSA post-quantum warning triggered >$4.5B in liquidations; the rebound
  followed Anthropic + OpenAI saying their encryption findings pose no
  immediate threat to the cryptography Bitcoin relies on. Resistance $50,000;
  support $45,000 / $45,849 (Dec 7 low). The Fed decision lands Dec 9.
"""

import os

# The call: two sentences, direction + catalyst + exact invalidation.
CALL = (
    "Bitcoin pushes toward a $50,000 test tomorrow as short-covering from the "
    "quantum-panic unwind keeps running into Wednesday's Fed decision, extending "
    "the rebound off Saturday's $40,875 low. "
    "The call is dead on a daily close below $45,000."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"call must be 1-400 chars, got {len(text)}"
    sentences = [s for s in text.split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"call must be 1-2 sentences, got {len(sentences)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters, {len(sentences)} sentences)")


if __name__ == "__main__":
    main()
