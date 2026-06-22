from pathlib import Path

from formats.flac import fix_flac
from formats.m4a import fix_m4a
from formats.mp3 import fix_mp3


def call_fix(path: Path, fix_subdirs=False):
    """Iterate over path(s) and apply format-specific fix functions."""

    supported_formats = {".flac": fix_flac, ".mp3": fix_mp3, ".m4a": fix_m4a}

    # single file path
    if path.is_file():
        suffix = path.suffix.lower()
        fix_func = supported_formats.get(suffix)
        if fix_func:
            fix_func(path)
        return

    # directory — use glob (iterative, no recursion depth risk)
    pattern = "**/*" if fix_subdirs else "*"
    for item in path.glob(pattern):
        if item.is_file():
            suffix = item.suffix.lower()
            fix_func = supported_formats.get(suffix)
            if fix_func:
                fix_func(item)
