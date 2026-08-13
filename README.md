# Codex Video Skills

Two reusable Codex skills for short-form video production:

- `produce-douyin-video`: turn narration or talking-head footage into a reviewed vertical video through timed transcription, storyboard approval, preview checks, and delivery QA.
- `create-live-clips`: analyze authorized livestream replays or long videos, rank explainable clip candidates, require human review, and export approved vertical clips.

## Install with Codex

Ask Codex to install one or both folders from this repository:

```text
Please install these Codex skills from GitHub:
- https://github.com/LilDan7/codex-video-skills/tree/main/skills/produce-douyin-video
- https://github.com/LilDan7/codex-video-skills/tree/main/skills/create-live-clips
```

After installation, start a new Codex turn and invoke:

```text
Use $produce-douyin-video to turn this narration into a reviewed vertical video.
Use $create-live-clips to analyze this authorized replay and export reviewed clips.
```

These skills describe guarded workflows. They do not bundle FFmpeg, transcription models, video frameworks, or third-party credentials. Codex must inspect the recipient's environment, report missing dependencies, and obtain required approvals before installing software, downloading protected media, publishing, or uploading files.
