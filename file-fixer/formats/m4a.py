from pathlib import Path

from file_edit_utils.ffmpeg import convert_file, probe, run_ffmpeg
from formats.flac import fix_flac
from utils.ffmpeg import convert_file, probe, run_ffmpeg


# useful for Dolby Atmos music which has flac codec inside m4a container
def convert_to_flac(audio_path: Path):
    # gets name of codec to see if the container has flac in it
    file_info = probe(audio_path)
    file_codec_name = file_info["streams"][0]["codec_name"]

    if file_codec_name.lower() == "flac":
        new_file_path = convert_file(audio_path, convert_to="flac")

        # fixs the new flac file with fix_flac()
        fix_flac(new_file_path)
    else:
        return


def fix_m4a(audio_path: Path):
    convert_to_flac(audio_path)
