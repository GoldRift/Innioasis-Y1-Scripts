import io
from pathlib import Path

from mutagen.flac import FLAC, Picture
from PIL import Image


def fix_album_art(audio_path: Path, size=(240, 240), format="flac"):

    # function to edit image bytes
    def edit_img(img_data: bytes):
        img = Image.open(io.BytesIO(img_data))

        # old image properties
        old_image_size = img.size
        old_image_format = img.format
        old_image_progression = img.info.get("progression", False)

        # variable to check if any change is actually required
        changes_required = False

        if old_image_size > size:
            img.thumbnail(size, Image.Resampling.LANCZOS)
            changes_required = True
        if old_image_format != "JPEG":
            changes_required = True
        if old_image_progression:
            changes_required = True

        # applies changes if any required
        if changes_required:
            # new image buffer
            img_byte_arr = io.BytesIO()

            img.save(img_byte_arr, format="JPEG", progressive=False, optimize=True)
            return img_byte_arr.getvalue()

        else:
            return False

    def flac():
        audio = FLAC(audio_path)
        # stops if no picture found
        if not audio.pictures:
            return

        # gets old picture from the first image in the list of pictures
        old_picture = audio.pictures[0].data

        # gets new image data
        img_data = edit_img(old_picture)

        if img_data is False:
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

    if format == "flac":
        flac()
