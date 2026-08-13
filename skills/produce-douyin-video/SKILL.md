---
name: produce-douyin-video
description: Turn a narration audio file or talking-head video into a reviewed Douyin-ready vertical video with word-timed transcription, sentence-level storyboard approval, evidence-led visuals, synchronized subtitles and animation, three-segment preview checks, final rendering, and delivery QA. Use when the user asks to 制作口播视频、音频配动画、真人口播粗剪、抖音竖屏成片、逐句分镜 or 字幕同步.
---

# 自动剪辑视频

Use audio as the source of truth for timing. Turn the video-production chat workflow into a repeatable process: inspect media, transcribe once, propose sentence-level shots, wait for approval, create synchronized visuals and subtitles, test three key sections, render once, and run delivery QA.

## Start

1. Read only the current audio, media, and any prior project explicitly named by the user.
2. Read [references/workflow.md](references/workflow.md). Merge a user-provided workflow only when it does not conflict with the user's current request.
3. Prefer video editing, programmatic video, and media-management skills already available in the environment. If `video-use`, `hyperframes`, or `media-use` is available, follow its entry and validation requirements. If a dependency is missing, report the gap and compatible alternatives before installing anything.
4. Keep original media, earlier renders, and transcription caches unchanged.
5. Check tools once at cold start: FFmpeg/FFprobe, Node.js 22+, the selected video framework, transcription capability, disk space, and credential availability. Do not reinstall working dependencies for every video.

## Workflow

1. Inspect duration, dimensions, frame rate, channels, and sample rate with `ffprobe`; extract a lossless WAV work track.
2. Create and cache one word-timed transcript. Correct names, numbers, and obvious errors; derive phrase timing and SRT from actual speech.
3. Build a sentence-level storyboard with start, end, subtitle, visual evidence, emphasis, animation cue, and privacy treatment.
4. Present narrative, visual direction, subtitle approach, evidence, CTA, and estimated duration. Mark unavailable evidence as required; never fabricate it.
5. **Stop and wait for storyboard approval.** End here when the user asked only for a plan.
6. After approval, write `DESIGN.md`, create static hero frames, then add deterministic motion and subtitles as the final visual layer.
7. Preview only the opening, the most complex evidence section, and the ending. Fix them before one full render.
8. Validate audio/video, subtitle timing, black frames, overlap, trails, privacy, and format through media inspection and sampled frames.
9. Deliver MP4, SRT, project files, and direct paths; record strategy, sources, exceptions, and the final version in the project log.

## Modes

- **Narration plus animation**: preserve the complete narration, build the visual track around it, and mux the original audio from zero when necessary.
- **Talking-head automatic edit**: use word timing and pauses to build an edit decision list; remove unusable gaps without cutting words, then add overlays and subtitles on the output timeline.

## Gates

- Do not start formal editing or full rendering before storyboard approval.
- Synchronize subtitles and motion to real speech, never average timing by character count.
- Lead with a verifiable result, number, or conflict when the content supports it.
- Do not cut inside a spoken word or Chinese syllable; leave a small safe margin and treat audio edges.
- Add subtitles after all other visual layers; show only one bottom subtitle group at a time.
- Redact private names, avatars, order numbers, paths, payments, and chats as needed.
- Run at most three self-correction rounds. Report remaining defects rather than hiding them with endless rerenders.
- Never claim the result is fully tested or ready to publish until all declared checks pass.
- If only audio is wrong, remux audio; if one scene is wrong, validate that range. Do not repeat transcription or rerender the full video without a reason.

## Default delivery

- 1080×1920, 30 fps, H.264, AAC, with audio and video starting at zero.
- High-contrast bold subtitles, normally 52–60 px at 1080×1920, no more than two lines, above platform UI.
- Preserve final MP4, SRT, transcript JSON, source project, and required media; remove failed renders and temporary QA frames only after confirmation.

Read [references/workflow.md](references/workflow.md) for storyboard, visual, file, QA, and failure-routing details.
