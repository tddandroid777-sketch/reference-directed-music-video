# Reference-Directed Music Video

Mimic the Mureka workflow for free with Muse's own media tools: a reference
video (or YouTube link) guides camera movement, actions, and visual style,
and a script or lyrics shape the story and shots before anything is generated.
Works from the user's Android: they send the reference, script, and song in
chat; Muse does the directing work and returns clips they can play and save.

## Inputs to collect (ask only for what's missing)

1. **Reference** — an uploaded video, a YouTube/other link, or stills. This
   sets camera moves, action beats, pacing, and visual style. Never copy a
   reference's copyrighted footage, characters, or lyrics into the output;
   mimic the *directing language* (shots, movement, mood), not the content.
2. **Script or lyrics** — the story beats, in order. If only lyrics, treat
   each section (verse/chorus/bridge) as a scene.
3. **Song** — uploaded audio, or generate/plan around a stated tempo and
   section lengths. Note total runtime; default clip plan is 9:16 vertical
   unless the user says otherwise.
4. **Cast lock** — the character's locked reference sheet / exact-form rule.
   For BLS Envoy Of The Begining: replicate the form exactly, do not change
   the animation style.

## Workflow

1. **Break down the reference.** Watch/read it and list, per beat: shot size
   (wide/medium/close), camera move (push-in, orbit, whip pan, handheld,
   static), subject action, lighting/color, and cut point. If it's a link
   you cannot watch, say so and ask for an upload or timestamps — never
   invent what the reference shows.
2. **Build the shot list.** Run the free helper to turn the script into a
   timed shot list, then edit it by hand:
   `python3 ~/workspace/custom-skills/reference_directed_music_video/scripts/shotlist.py script.txt --bpm 120 --style "<reference style notes>"`
   Each shot gets: time range, lyric/script line, shot size, camera move,
   action, and a generation prompt carrying the cast lock + style notes.
3. **Show the shot list first** when the video is longer than ~15 seconds or
   the user asked to direct it; for short clips, generate and show.
4. **Generate shot by shot** with the media video tool, one prompt per shot,
   always restating: exact character form, animation style, camera move,
   action, and "no text, no watermark" unless text is wanted. Keep each clip
   to one clear action so cuts land on beats.
5. **Assemble** clips in order (ffmpeg if available), trim to the beat grid
   from the shot list, lay the song under, and export one vertical MP4.
   Check the export plays, has audio, and matches the planned runtime.
6. **Deliver** the MP4 in chat with the shot list, and note honestly which
   reference beats were matched and which drifted. Offer one fix pass on the
   weakest shot rather than regenerating everything.

## Rules

- Free-tier only: Muse's built-in generation and local tools. Never sign the
  user up for Mureka or any paid service, and never spend credits/money
  without explicit approval.
- Style mimicry yes, content copying no: no reproducing copyrighted lyrics,
  melodies, footage, or another artist's likeness from a reference.
- Character consistency beats spectacle: if a shot breaks the cast lock,
  regenerate that shot before assembling.
- Disclose AI generation when the output is headed for a jam, contest, or
  public post that requires it.
