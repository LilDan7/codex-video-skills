"""Non-mutating environment check for produce-douyin-video."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path


def version(executable: str, flag: str = "-version") -> dict[str, str | bool]:
    path = shutil.which(executable)
    if not path:
        return {"available": False, "path": "", "version": ""}
    try:
        result = subprocess.run(
            [path, flag], capture_output=True, text=True, timeout=10, check=False
        )
        first = (result.stdout or result.stderr).splitlines()[0]
    except (OSError, subprocess.SubprocessError, IndexError):
        first = "version unavailable"
    return {"available": True, "path": path, "version": first}


def main() -> int:
    parser = argparse.ArgumentParser(description="Check video production prerequisites")
    parser.add_argument("--work-dir", type=Path, default=Path.cwd())
    args = parser.parse_args()
    work_dir = args.work_dir.expanduser().resolve()
    if not work_dir.exists() or not work_dir.is_dir():
        parser.error(f"work directory does not exist: {work_dir}")

    usage = shutil.disk_usage(work_dir)
    report = {
        "work_dir": str(work_dir),
        "disk_free_gib": round(usage.free / (1024**3), 2),
        "ffmpeg": version("ffmpeg"),
        "ffprobe": version("ffprobe"),
        "node": version("node", "--version"),
        "python": version("python", "--version"),
        "elevenlabs_key_present": bool(os.environ.get("ELEVENLABS_API_KEY", "").strip()),
    }
    warnings: list[str] = []
    ffmpeg_path = Path(str(report["ffmpeg"]["path"]))
    ffprobe_path = Path(str(report["ffprobe"]["path"]))
    if ffmpeg_path.parent != ffprobe_path.parent:
        warnings.append("ffmpeg and ffprobe resolve from different directories")
    if "2018" in str(report["ffmpeg"]["version"]):
        warnings.append("ffmpeg appears old; verify required filters before a long render")
    if report["python"]["version"] == "version unavailable":
        warnings.append("PATH python is not runnable; use the host's discovered Python executable")
    if report["disk_free_gib"] < 10:
        warnings.append("less than 10 GiB free in the work directory")
    report["warnings"] = warnings
    # ASCII escapes keep JSON legible even under legacy Windows console encodings.
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0 if report["ffmpeg"]["available"] and report["ffprobe"]["available"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
