#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the winning formula (candidate C18: template-first, full workflow
with negative prompt, Topaz 4K and QC gate) to /output/entry.txt.
Gate: UTF-8 text, 1 to 1000 characters, not only whitespace.

Selection: 24 candidates over 3 rounds; CrowLLM panel on finalists C18/C19/C20
(2 runs, 36 games, only 5 parseable verdicts — panel degraded by empty
responses, rate limits and 503s; combined C18: 2, C19: 1, C20: 2, effectively
tied). C18 kept on criterion order: it leads with the prompt formula
(criterion 1, most important) and matches C20 on every other criterion.
"""

import os

ENTRY = (
    "MILO FORMULA \u2014 every scene: [LOCK] + scene + action + camera + light + sound. "
    "LOCK (paste verbatim every scene): 'Milo, a small orange tabby kitten, round face, "
    "big amber eyes, white chest patch, pink nose, short tail with dark-orange rings, "
    "kitten-sized against doorways.' "
    "SCENES: 1 Rainy street \u2014 Milo shelters under an awning, wide, cold blue. "
    "2 Puddles \u2014 he follows a warm glow, low tracking. "
    "3 The lantern \u2014 he finds a glowing paper lantern, close-up, amber on fur. "
    "4 First light \u2014 lantern lights his face, slow push-in. "
    "5 Glow spreads \u2014 whole street warms, dolly out. "
    "SOUND LOCK (same every scene): soft rain -18 dB, lantern hum 220 Hz, one gentle piano motif, "
    "no dialogue, soft narrator only in scene 1. "
    "WORKFLOW: character sheet + reference image locked; Kling 2.1, seed 4177, 24fps, 16:9, cfg 7, 5s clips; "
    "negative: extra limbs, morphing, colour drift; Topaz 4K; DaVinci teal/amber; -16 LUFS. "
    "QC: reject stripes, eyes or scale drift; regenerate same seed."
)


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1..1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
