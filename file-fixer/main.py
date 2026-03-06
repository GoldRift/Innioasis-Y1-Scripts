import argparse
import sys
from pathlib import Path
from typing import TypedDict

from formats.flac import fix_flac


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
    if path.is_file():
        fix_flac(path)
    else:
        ### NOTE: make it so pathlib can iterdir and check if the suffix equals specfic music formats., and if suffix == "format" run according fix for the format
        for item in sorted(path.glob("*.flac", case_sensitive=False)):
            call_fix(item)

        # if fix subdirectories argument is enabled, go through each directory in the path, and do loop above with the fix_flac again on each dir
        if fix_subdirs:
            for dirs in path.iterdir():
                if dirs.is_dir():
                    call_fix(dirs)


def main():
    arguments = argument_manager()

    path = arguments["path"]
    fix_subdirs = arguments["fix_subdirs"]

    if path.exists():
        # change_cover_size(path)
        call_fix(path, fix_subdirs)
        sys.exit(0)
    else:
        print("Enter a valid path")
        sys.exit(1)


if __name__ == "__main__":
    main()
