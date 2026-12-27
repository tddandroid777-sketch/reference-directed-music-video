# Reference-Directed Music Video

A free skill for directing an AI music video from a reference video
(or link) plus a script: the reference guides camera movement, actions,
and visual style, and the script shapes the story and shots before
anything is generated.

Send a reference, your script or lyrics, and your song. The assistant
breaks the reference into shot size, camera move, action, and mood per
beat, builds a timed shot list matched to the tempo, generates each
shot keeping the character's locked form and animation style, and cuts
the clips together into one vertical video.

## What's included

- `SKILL.md` — the full workflow, inputs, and rules.
- `skill.yaml` — the skill descriptor.
- `scripts/shotlist.py` — a free shot-list builder (Python 3,
  standard library only).
- `examples/script.txt` — a sample script to try the tool with.

## Try the shot-list tool

```bash
python3 scripts/shotlist.py examples/script.txt --bpm 120 \
  --style "anime, moonlit snow, golden light trails" \
  --cast "exact character form, locked reference"
```

Each non-empty script line becomes one shot with a time range, camera
move, and a generation prompt carrying the cast lock and style notes.

## Rules baked in

- Free-tier only; no paid signups or spending without explicit approval.
- Style mimicry yes, content copying no: no reproducing copyrighted
  lyrics, melodies, footage, or another artist's likeness.
- Character consistency beats spectacle; shots that break the cast
  lock get regenerated before assembly.
- AI generation is disclosed wherever a jam, contest, or platform
  requires it.

## AI disclosure

This skill and its helper tool were written with AI assistance and
reviewed by the repository owner before publication.
