#!/usr/bin/env python3
import os
import re
import shutil
import time
from pathlib import Path


TAG = re.compile(r"\s*\[(FitGirl HV Repack|FitGirl Repack)\]\s*", re.IGNORECASE)


def clean_name(name):
    cleaned = TAG.sub(" ", name).strip()
    cleaned = re.sub(r"\s{2,}", " ", cleaned).replace(" .", ".")
    return cleaned or name


def free_path(path):
    if not path.exists():
        return path

    parent = path.parent
    stem = path.stem if path.suffix else path.name
    suffix = path.suffix
    n = 2
    while True:
        candidate = parent / f"{stem} ({n}){suffix}"
        if not candidate.exists():
            return candidate
        n += 1


def move_completed(games_dir):
    root = Path(games_dir)
    completed = root / "_Completed"
    completed.mkdir(parents=True, exist_ok=True)

    moved = 0
    for src in sorted(completed.iterdir(), key=lambda p: p.name.lower()):
        if src.name.startswith("."):
            continue

        dst = free_path(root / clean_name(src.name))
        print(f"moving {src.name!r} -> {dst.name!r}", flush=True)
        shutil.move(str(src), str(dst))
        moved += 1
    return moved


def main():
    games_dir = os.environ.get("GAMES_DIR", "/games")
    interval = int(os.environ.get("SCAN_INTERVAL", "30"))

    print(f"watching {games_dir}/_Completed every {interval}s", flush=True)
    while True:
        try:
            move_completed(games_dir)
        except Exception as exc:
            print(f"error: {exc}", flush=True)
        time.sleep(interval)


if __name__ == "__main__":
    main()
