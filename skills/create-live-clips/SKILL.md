---
name: create-live-clips
description: Analyze an authorized Douyin livestream replay or local long-form video, create explainable clip candidates from transcript meaning, vocal emotion and visual evidence, let the user review and trim boundaries, then export vertical MP4, subtitles and copy artifacts. Use when the user asks for 直播切片、回放选片、爆点片段、情绪峰值、候选片段评分、切片工作台 or 批量竖屏导出.
---

# Create Live Clips

Use automated analysis to narrow the search space while keeping final selection with the user. Never promise virality or present cold-start estimates as observed results.

## Start

1. Confirm that the input is publicly accessible or authorized by the user. Do not bypass login, payment, privacy, or regional access controls.
2. Read [references/workflow.md](references/workflow.md). If the current project has an explicit workbench entry such as a README, product spec, or startup script, read and merge it; do not search unrelated old projects.
3. Inspect existing local capability without reinstalling: Node.js, FFmpeg/FFprobe, media service, transcription, acoustic-emotion model, and language packs. Report missing capabilities before installing anything.
4. Keep source video, analysis cache, edit decisions, test renders, and final versions separate.

## Workflow

1. Import an authorized link or local video and expose acquisition/parse failures clearly.
2. Create a word-timed transcript and sample relevant on-screen OCR as supporting evidence.
3. Analyze acoustic emotion, pauses, pace, volume, semantic completeness, hook/conflict, information density, visual usability, and risks.
4. Scan the full duration and return explainable candidates with start/end, title, rationale, evidence, component scores, risks, and confidence.
5. Let the user preview, search, sort, approve/reject, and adjust boundaries. Snap cuts to word timing and natural pauses.
6. **After approval**, generate one test clip. Batch-export only after that clip passes review.
7. Export vertical MP4, SRT, and copy artifacts; save task status, export records, and project history when the workbench supports them.
8. Report successes, failures, model/language boundaries, and direct output paths.

## Candidate requirements

- Each clip must stand alone with enough context and a complete semantic payoff.
- Make ranking explainable across semantics, acoustic emotion, hook/conflict, information density, visual usability, and risk.
- Treat OCR as uncertain visual evidence; never silently repair it into a fact.
- Label cold-start scores as estimates. Do not claim traffic or viral probability without observed publishing data.
- Deduplicate similar candidates before batch export.

## Export gates

- Do not batch-render or publish without user approval.
- Default to 1080×1920; allow 720×1280 when requested and supported.
- Cut and validate media with FFmpeg, including start time, duration, and playability.
- Mark subtitle burn-in, translation, and acoustic emotion as available only after local capability checks pass.
- Automatic upload, publishing, or third-party messaging requires separate explicit authorization.

## Workbench entry

When the user provides a workbench project, inspect its package manifest, README, and startup scripts and use declared commands. Without a project, do not pretend a full UI exists; produce an explainable candidate list and export plan, or state that a workbench must first be built. Never assume a fixed path, port, or installed model.

Read [references/workflow.md](references/workflow.md) for scoring, boundary, preview, and acceptance details.
