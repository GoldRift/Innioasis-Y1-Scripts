from pathlib import Path

from file_edit_utils.album_cover_fix import edit_img
from file_edit_utils.ffmpeg import probe
from file_edit_utils.ffmpeg import run_ffmpeg as ffmpeg
from mutagen.flac import FLAC, Picture


def change_cover(audio_path: Path, size: tuple = (240, 240)):
    audio = FLAC(audio_path)
    # stops if no picture found
    if not audio.pictures:
        return

    # gets old picture from the first image in the list of pictures
    old_picture = audio.pictures[0].data

    # gets new image data
    img_data = edit_img(old_picture, size)

    if img_data is None:
        # returns since there is no changes required
        return

    # create a mutagen picture object
    new_image = Picture()
    new_image.data = img_data
    new_image.type = 3
    new_image.mime = "image/jpeg"
    new_image.width = size[0]
    new_image.height = size[1]
    new_image.depth = 24

    # clear and add a new image
    audio.clear_pictures()
    audio.add_picture(new_image)
    audio.save()


def change_sample_rate_or_sample_format(
    audio_path: Path, sample_rate=44100, sample_format="s16"
):

    # created a seperate dict to make else of if not any(options.values()) is not activated everytime
    default_options = {
        "map": "0",
        "c:v": "copy",  # copies the original cover, so it doesn't auto convert to png
    }

    # only change the ar or sample_fmt if needed
    options: dict[str, str | int] = {}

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
        new_options = {**default_options, **options}
        ffmpeg(audio_path, new_options)


def fix_flac(audio_path: Path):
    change_cover(audio_path)
    change_sample_rate_or_sample_format(audio_path)
