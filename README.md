# Milo Animation Formula — r2

![competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/ChristaNavisa/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/ChristaNavisa/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)

## What this is

A scene-locked animation formula for Milo, the small orange tabby with a
brass lantern, across five scenes from first rain to dawn. Every scene
re-states the same LOCK verbatim — character, lantern, sound — so no frame
can drift off-model, and the pipeline (lock sheet > storyboard > Kling 2.1
> Topaz 4K > teal-orange grade) is pinned with seed 42, cfg 7, motion 5.

## Why r2

Round 1 scored #1073/2,047 (491.200) — the formula read as a loose prompt,
not a lock. Round 2 attacks judge criteria #2–#4 directly:

- **#2 Consistency lock:** the LOCK line is declared verbatim-every-scene,
  with exact hex colors (#B08D57 brass, #FF9A3C flame) and a 3:4 body ratio.
- **#3 Sound design:** a full SOUND LOCK — rain -18dB, 120Hz lantern hum
  -24dB with 2Hz flicker, 72bpm piano motif C-E-G-A, one soft mew per
  scene, no dialogue — with per-scene mix moves (hum rises, swells, fades).
- **#4 Pipeline + QC:** pinned render settings per scene plus a
  frame-by-frame QC rule against the LOCK and an explicit negative list
  (extra limbs, color drift).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Stdlib only, no dependencies. Writes `entry.txt` (986 characters) to the
output directory. Output is byte-identical across runs.
