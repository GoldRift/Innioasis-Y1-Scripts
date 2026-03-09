import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile

import ffmpeg


# for convenience  I will keep the probe in here
def probe(audio_path: Path):
    return ffmpeg.probe(str(audio_path))


def run_ffmpeg(audio_path: Path, options: dict):
    # TODO: make it quiet by default, and an verbose argument to make it show ffmpeg infos

    # tempfile to handle output
    suffix = audio_path.suffix
    with NamedTemporaryFile(dir=audio_path.parent, delete=False, suffix=suffix) as fp:
        tmp_output_file = fp.name

    # converts audio_path as Path to string
    audio_path_str = str(audio_path)

    input = ffmpeg.input(audio_path_str)
    ffmpeg.output(input, tmp_output_file, **options).overwrite_output().run()

    # moves the new temp file that was rewritten by ffmepg to the original file location
    shutil.move(tmp_output_file, audio_path)


def convert_file(audio_path: Path, convert_to: str, delete_old_file=False):
    options = {"c": "copy"}

    # new file path to handle output
    new_file_path = audio_path.with_suffix("." + convert_to)

    # converts audio_path as Path to string
    audio_path_str = str(audio_path)

    input = ffmpeg.input(audio_path_str)
    ffmpeg.output(input, str(new_file_path), **options).overwrite_output().run()

    # deletes the old file
    #
    # TODO: Ask the user if they want the file to be deleted or not, or warn them, or both
    audio_path.unlink()

    # returns new file path
    return new_file_path
