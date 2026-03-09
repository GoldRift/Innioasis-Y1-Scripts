import sys

from utils.argument_manager import command_line_arguments as argument_manager
from utils.file_fixer import call_fix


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
