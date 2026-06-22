import sys
from pathlib import Path

from formats.flac import fix_flac
from formats.m4a import fix_m4a
from formats.mp3 import fix_mp3


def fix_file(path: Path, supported_formats: dict) -> None:
    """Apply the matching fix function to a single file, catching errors."""
    suffix = path.suffix.lower()
    fix_func = supported_formats.get(suffix)
    if fix_func is None:
        return
    print(f"  {path.name}")
    try:
        fix_func(path)
    except Exception as e:
        print(f"  ERROR: {path.name} — {e}", file=sys.stderr)


def call_fix(path: Path, fix_subdirs=False):
    """Iterate over path(s) and apply format-specific fix functions."""

    supported_formats = {".flac": fix_flac, ".mp3": fix_mp3, ".m4a": fix_m4a}

    if path.is_file():
        fix_file(path, supported_formats)
        return

    pattern = "**/*" if fix_subdirs else "*"
    seen = 0
    for item in sorted(path.glob(pattern)):
        if item.is_file() and item.suffix.lower() in supported_formats:
            seen += 1
            print(f"[{seen}] ", end="", flush=True)
            fix_file(item, supported_formats)
    print(f"\nDone — processed {seen} file(s)")
