import argparse
import sys
from pathlib import Path

from utils.flac import fix_flac

# from utils.flac import fix_flac


def valid_music_folder(path: Path):
    # checks if the folder contains music files
    if path.is_dir():
        if sorted(path.glob("*.flac", case_sensitive=False)):
            return True
    return False


def call_fix(path: Path):

    # flac
    if path.is_dir():
        for item in sorted(path.glob("*.flac", case_sensitive=False)):
            fix_flac(item)


def main():
    # arugments manager
    parser = argparse.ArgumentParser(
        prog="Innioasis File Fixer",
        description="Fixes common innioasis/rockbox file issues",
    )
    parser.add_argument("-P", "--path", help="enter the path to your music files")
    args = parser.parse_args()
    path = Path(args.path)

    if valid_music_folder(path):
        # change_cover_size(path)
        call_fix(path)
        sys.exit(0)
    else:
        print("Enter a valid path")
        sys.exit(1)


if __name__ == "__main__":
    main()
