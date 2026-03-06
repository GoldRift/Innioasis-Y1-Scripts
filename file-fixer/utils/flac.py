import json
from pathlib import Path

from utils.album_cover_fix import fix_album_art
from utils.ffmpeg import probe
from utils.ffmpeg import run_ffmpeg as ffmpeg


def change_cover():
    pass


def change_sample_rate_or_sample_format(
    audio_path: Path, sample_rate=44100, sample_format="s16"
):
    # only change the ar or sample_fmt if needed
    options: dict[str, str | int] = {
        "map": "0",
        "c:v": "copy",  # copies the original cover, so it doesn't auto convert to png
    }

    # gets file info from ffmpeg.probe
    file_info = probe(audio_path)
    file_sample_rate = file_info["streams"][0]["sample_rate"]
    file_sample_fmt = file_info["streams"][0]["sample_fmt"]

    if int(file_sample_rate) > sample_rate:
        options["ar"] = sample_rate
    if file_sample_fmt != sample_format:
        options["sample_fmt"] = sample_format

    # returns since there is no need to change anything
    if not any(options.values()):
        return
    else:
        ffmpeg(audio_path, options)


def fix_flac(audio_path: Path):
    fix_album_art(audio_path, format="flac")
    change_sample_rate_or_sample_format(audio_path)
