# Codex on Windows

Use this reference for the first run on a Windows machine.

- Resolve helpers relative to this skill, not a Unix home-directory example.
- Use absolute quoted paths and PowerShell `-LiteralPath` for Chinese, spaced, or cross-drive paths.
- Discover Codex Desktop bundled Python and Node runtimes before installing duplicates.
- Prefer an existing modern FFmpeg/FFprobe pair; record their versions in `edit/project.md`. Do not silently mix unrelated binaries.
- Keep all generated files under the selected video's `edit` directory. Treat source media as read-only.
- Never print or copy `.env` values. Preflight reports only whether a credential exists.
- Use argument arrays for subprocesses; never interpolate transcript, OCR, filenames, or imported metadata into shell commands.
- If the default drive lacks safe render headroom, select an explicit work directory on another drive before rendering.
- Smoke-test one short range when paths contain non-ASCII characters before starting a full render.

Authorization modes:

- **Review-first:** show the storyboard and wait.
- **Autonomous:** write the storyboard and assumptions to `edit/project.md`, continue through preview, render, and QA, and stop only for missing source/credentials, unsafe external actions, or a material ambiguity that changes the requested result.
