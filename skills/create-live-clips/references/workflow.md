# Live Clip Reference

## Input and access

- Accept public replay links, local media, or recordings the user is authorized to process.
- Fail clearly for private, deleted, newly authenticated, region-blocked, or unsupported media.
- Validate media metadata and disk space before full analysis of long sources.

## Candidate score

Keep component evidence instead of only a total:

| Dimension | Evidence |
|---|---|
| Semantic completeness | Clear subject, premise, and payoff when watched alone |
| Hook and conflict | A concrete problem, contrast, number, or claim near the opening |
| Information density | Reusable judgment, steps, story, or insight |
| Acoustic emotion | Volume, pace, pitch, pauses, laughter, and emotion peaks |
| Visual usability | Visible subject, manageable occlusion, relevant on-screen evidence |
| Risk | Missing context, private data, copyright, exaggeration, duplication, low confidence |

Make every total traceable to components. Human approval overrides the score.

## Boundary rules

- Snap start and end to word timing or natural pauses.
- Keep the shortest context required to understand the opening and the complete payoff at the end.
- Never cut inside a word or Chinese syllable.
- Leave a small breathing margin to prevent pops and abrupt cuts.
- Recalculate duration, subtitle timing, and risk after every boundary change.

## Test and batch export

1. Require at least one approved candidate.
2. Generate one test clip and inspect framing, audio/video, subtitles, and cut edges.
3. Batch-export the remaining approved clips only after the test passes.
4. Record candidate ID, boundaries, resolution, subtitle/translation state, and path for every output.

## Acceptance

- Playhead and clip edges are adjustable when a UI exists; keyboard fine tuning works.
- Task status exposes acquisition, transcription, analysis, export progress, and failures.
- Export records locate or replay generated outputs.
- Project history restores boundaries and approval decisions.
- Acoustic emotion is labeled connected only when real audio inference ran.
- MP4 and SRT timelines agree; outputs are playable and non-empty.

## Limits

- High potential is a ranking aid, not a traffic guarantee.
- OCR, transcript, emotion, and translation can be wrong; show low confidence.
- Automatic publishing is outside the default workflow.
- Report missing models, services, or language packs with recoverable next steps.
