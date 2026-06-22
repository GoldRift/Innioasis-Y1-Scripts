import io
from pathlib import Path

from PIL import Image

from file_edit_utils.album_cover_fix import edit_img
from file_edit_utils.ffmpeg import probe
from file_edit_utils.ffmpeg import run_ffmpeg as ffmpeg
from mutagen.flac import FLAC, Picture


def change_cover(audio_path: Path, size: tuple[int, int] = (240, 240)):
    audio = FLAC(audio_path)
    if not audio.pictures:
        return

    old_picture = audio.pictures[0].data
    img_data = edit_img(old_picture, size)

    if img_data is None:
        return

    # build new picture from resized/re-encoded image data
    with io.BytesIO(img_data) as buf:
        preview = Image.open(buf)
        actual_w, actual_h = preview.size

    new_image = Picture()
    new_image.data = img_data
    new_image.type = 3
    new_image.mime = "image/jpeg"
    new_image.width = actual_w
    new_image.height = actual_h
    new_image.depth = 24

    audio.clear_pictures()
    audio.add_picture(new_image)
    audio.save()


def change_sample_rate_or_sample_format(
    audio_path: Path, sample_rate=44100, sample_format="s16"
):
    """Downsample audio if sample rate or format exceeds target.
    Runs ffmpeg first (may strip cover metadata), then cover is
    re-applied by the caller (fix_flac -> change_cover).
    """

    base_options: dict[str, str | int] = {
        "map": "0",
        "map_metadata": "0",  # preserve global metadata
    }

    options: dict[str, str | int] = {}

    file_info = probe(audio_path)
    file_sample_rate = file_info["streams"][0]["sample_rate"]
    file_sample_fmt = file_info["streams"][0]["sample_fmt"]

    if int(file_sample_rate) > sample_rate:
        options["ar"] = sample_rate
    if file_sample_fmt != sample_format:
        options["sample_fmt"] = sample_format

    if not options:
        return

    ffmpeg(audio_path, {**base_options, **options})


def fix_flac(audio_path: Path):
    # run ffmpeg first (may strip cover art), then re-apply cover via mutagen
    try:
        change_sample_rate_or_sample_format(audio_path)
    except Exception as e:
        print(f"  WARN: sample-rate fix failed for {audio_path.name} — {e}", file=sys.stderr)
    try:
        change_cover(audio_path)
    except Exception as e:
        print(f"  WARN: cover fix failed for {audio_path.name} — {e}", file=sys.stderr)
