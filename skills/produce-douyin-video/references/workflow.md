# Production Reference

## Storyboard

| Start | End | Spoken subtitle | Visual evidence | Emphasis | Animation cue | Privacy | Status |
|---:|---:|---|---|---|---|---|---|
| 0.00 | 0.00 |  |  |  |  |  | Pending approval |

Use actual audio timing. Give every sentence a relevant visual. Mark missing evidence as required.

## Visual baseline

- Yellow: opportunity and key numbers.
- Blue: tools, steps, and process.
- Red: risks, errors, and conflict.
- Green: validation and real results.
- Add one information point every 1–4 seconds and emphasize only one main point at once.
- Avoid generic AI portraits, neon grids, code rain, fake dashboards, decorative motion, and continuous full-sentence title cards.

## Project shape

```text
<video-name>/
└─ edit/
   ├─ project.md
   ├─ takes_packed.md
   ├─ edl.json
   ├─ transcripts/source.json
   ├─ master.srt
   ├─ composition/DESIGN.md
   ├─ composition/index.html
   ├─ verify/
   ├─ preview-v1.mp4
   └─ final-v1.mp4
```

Create `edl.json` only for edited talking-head footage. Increment preview and final versions; never overwrite an earlier reviewable output.

## Programmatic video checks

When HyperFrames is available, run its current lint, validate, and inspect commands on the project and at opening/complex/ending timestamps. Run its environment doctor before retrying unexplained failures. If visuals render correctly without audio, mux the original track from zero with FFmpeg instead of rerendering visuals.

## Three previews

1. Opening 0–15 seconds: hook clarity and subtitle/motion sync.
2. Most complex evidence section: overlap, legibility, and privacy.
3. Last 5 seconds: one clear, low-friction CTA.

## Final QA

- Complete audio without clipping, silence, duplication, or pops.
- Sentence-level subtitle sync, normally within 150 ms of the spoken phrase, two lines maximum, no overlap or occlusion.
- No unexplained black frame lasting 2 frames or more, trails, flashes, typos, bad crops, or old-scene residue.
- Claims about payments, views, customers, comments, or outcomes use real evidence.
- Inspect transitions, long subtitles, first and last two seconds, and at least two middle samples.
- Confirm codec, dimensions, frame rate, audio track, and duration with `ffprobe`.

## Failure routing

- Audio issue: remux audio only.
- Local subtitle drift: return to word timing; do not hide it with a global offset.
- Black source video: inspect keyframes, then use a proxy transcode or verified still.
- Single-scene issue: render only the affected range for validation.
- Low disk space: stop, select an explicit work path with enough space, then continue.
