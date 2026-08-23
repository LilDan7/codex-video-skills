# Codex Video Skills

Two reusable Codex skills extracted from the author's real Codex chat workflows:

- `produce-douyin-video`（自动剪辑视频）: turn narration or talking-head footage into a reviewed or explicitly autonomous vertical-video workflow through timed transcription, a persisted storyboard, three preview checks, one full render, and delivery QA.
- `content-growth-radar`（爆点雷达）: analyze public or authorized short videos, separate transcript/OCR/opinion/inference evidence, explain viral signals, accumulate samples, and generate non-copying topic or learning packages.

## Install with Codex

Ask Codex to install one or both folders from this repository:

```text
Please install these Codex skills from GitHub:
- https://github.com/LilDan7/codex-video-skills/tree/main/skills/produce-douyin-video
- https://github.com/LilDan7/codex-video-skills/tree/main/skills/content-growth-radar
```

After installation, start a new Codex turn and invoke:

```text
Use $produce-douyin-video to turn this narration into a reviewed vertical video.
Use $content-growth-radar to analyze this video and generate evidence-based new topics.
```

These skills describe guarded workflows. They do not bundle FFmpeg, transcription models, video frameworks, or third-party credentials. Codex must inspect the recipient's environment, report missing dependencies, and obtain required approvals before installing software, downloading protected media, publishing, or uploading files.
