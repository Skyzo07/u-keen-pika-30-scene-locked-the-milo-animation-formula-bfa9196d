# u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Skyzo07/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Skyzo07/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Scene-Locked: The Milo Animation Formula — make.fun entry

## Run it

```
python3 main.py
```

Writes the formula to `/output/entry.txt` (964 characters): a prompt template
applied scene by scene to Milo the Orange Cat and the Rain Lantern, a verbatim
character lock, a sound lock (rain, lantern hum, piano, voice direction), and
a concrete Kling 2.1 workflow with seed, settings, negative prompt, upscale,
grade and loudness — plus a QC gate that rejects any shot where Milo drifts.

## How it was chosen

24 candidates over 3 improvement rounds (see `../candidates.md`), finalists
C18/C19/C20 judged head-to-head in both orders by a CrowLLM panel
(`../panel.py`, `../panel-results.json`, `../panel-results-2.json`). The panel
was degraded (empty responses, rate limits, 503s: 5 parseable verdicts in 36
games, effectively tied); C18 was kept because it leads with the prompt
formula — the judge's first and most important criterion — and matches the
other finalists on every other criterion.
