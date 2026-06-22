from pathlib import Path

from file_edit_utils.album_cover_fix import edit_img
from mutagen.id3 import ID3
from mutagen.id3._frames import APIC


def change_cover(audio_path: Path, size: tuple = (240, 240)):
    audio = ID3(audio_path)

    # gets old picture from apic tag
    # only if it is the front cover
    old_picture = None
    for tag in audio.getall("APIC"):
        if tag.type == 3:
            old_picture = tag.data

    # stops if no picture found
    if not old_picture:
        return

    # gets new image data
    img_data = edit_img(old_picture, size)

    # returns since there is no changes required
    if img_data is None:
        return

    # deletes all old apic
    audio.delall("APIC")

    # adds new apic tag
    audio.setall(
        "APIC",
        [
            APIC(
                encoding=3,
                mime="image/jpeg",
                type=3,
                data=img_data,
            )
        ],
    )
    audio.save()


def fix_mp3(audio_path: Path):
    try:
        change_cover(audio_path)
    except Exception as e:
        print(f"  WARN: cover fix failed for {audio_path.name} — {e}", file=sys.stderr)
