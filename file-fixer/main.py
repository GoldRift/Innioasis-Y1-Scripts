import argparse
import sys
from pathlib import Path
from typing import TypedDict

from formats.flac import fix_flac
from formats.m4a import fix_m4a
from formats.mp3 import fix_mp3


def argument_manager():
    # dict of all arguments
    class Arguments(TypedDict):
        path: Path
        fix_subdirs: bool

    # arguments manager
    parser = argparse.ArgumentParser(
        prog="Innioasis File Fixer",
        description="Fixes common innioasis/rockbox file issues",
        allow_abbrev=True,
    )

    # path
    parser.add_argument(
        "-P",
        "--path",
        help="enter the path to your music files",
        type=Path,
    )

    # fix subdirs
    parser.add_argument(
        "-s",
        action="store_true",
        help="enables fixing music files in the subdirectories of the entered path",
    )

    # parse args
    args = parser.parse_args()

    # calls help and returns if the user doesn't provide an argument
    if not any(vars(args).values()):
        parser.print_help()
        sys.exit(1)
    else:
        arguments: Arguments = {"path": Path(args.path), "fix_subdirs": args.s}

        # additional check to see if user targeted a file but had the option of fix subdirs enabled
        if arguments["path"].is_file() and arguments["fix_subdirs"]:
            print(
                "You entered to check subdirectories while pointing to a file. I will disable the check subdirectories argument for you"
            )
            arguments["fix_subdirs"] = False

        return arguments


def call_fix(path: Path, fix_subdirs=False):

    # list of supported formats with their according fix functions
    supported_formats = {".flac": fix_flac, ".mp3": fix_mp3, ".m4a": fix_m4a}

    # initially checks if it is a file, because call_fix can directly take a file path
    # checks if that file matches a supported format
    # if it does, call the function assoicated with the supported format
    if path.is_file():
        for i in supported_formats:
            if path.suffix.lower() == i:
                supported_formats[i](path)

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


def main():
    arguments = argument_manager()

    path = arguments["path"]
    fix_subdirs = arguments["fix_subdirs"]

    if path.exists():
        call_fix(path, fix_subdirs)
        sys.exit(0)
    else:
        print("Enter a valid path")
        sys.exit(1)


if __name__ == "__main__":
    main()
