from pathlib import Path

from formats.flac import fix_flac
from formats.m4a import fix_m4a
from formats.mp3 import fix_mp3


def call_fix(path: Path, fix_subdirs=False):

    # list of supported formats with their according fix functions
    supported_formats = {".flac": fix_flac, ".mp3": fix_mp3, ".m4a": fix_m4a}

    # initially checks if it is a file, because call_fix can directly take a file path
    # checks if that file matches a supported format
    # if it does, call the function assoicated with the supported format
    if path.is_file():
        for suffix, fix_func in supported_formats.items():
            if path.suffix.lower() == suffix:
                fix_func(path)

    # if it is not a file, assumes it is folder
    # checks each item in the folder with iterdir
    # if a item is a file, directly calls call_fix(with_file_path)
    # if not, checks if the user wants to fix subdirs
    # if so, call_fix(with_directory_path)
    else:
        for item in path.iterdir():
            if item.is_file():
                call_fix(item)
            else:
                # only if fix subdirs argument is enabled
                if fix_subdirs:
                    call_fix(item)
