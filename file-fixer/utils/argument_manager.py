import argparse
import sys
from pathlib import Path
from typing import TypedDict


def command_line_arguments():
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
        "--fix-subdirs",
        dest="fix_subdirs",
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
        arguments: Arguments = {"path": Path(args.path), "fix_subdirs": args.fix_subdirs}

        # additional check to see if user targeted a file but had the option of fix subdirs enabled
        if arguments["path"].is_file() and arguments["fix_subdirs"]:
            print(
                "You entered to check subdirectories while pointing to a file. I will disable the check subdirectories argument for you"
            )
            arguments["fix_subdirs"] = False

        return arguments
