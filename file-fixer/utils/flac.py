import io

from mutagen.flac import FLAC, Picture
from PIL import Image


def change_cover_size(audio_path, size=(240, 240)):
    # audio cover art should be less than 500x500 preferably 240x240 with a baseline jpg, not progressive, and format should be jpeg

    audio = FLAC(audio_path)
    # stops if no picture found
    if not audio.pictures:
        return

    # gets old picture from the first image in the list of pictures
    old_picture = audio.pictures[0]
    img = Image.open(io.BytesIO(old_picture.data))

    # old image properties
    old_image_size = img.size
    old_image_format = img.format
    old_image_progression = img.info.get("progression", False)

    # variable to check if any change is actually required
    changes_required = False

    # new image buffer
    img_byte_arr = io.BytesIO()

    if old_image_size > size:
        img.thumbnail(size, Image.Resampling.LANCZOS)
        changes_required = True
    if old_image_format != "JPEG":
        changes_required = True
    if old_image_progression:
        changes_required = True

    # applies changes if any required
    if changes_required:
        img.save(img_byte_arr, format="JPEG", progressive=False, optimize=True)
        print(f"Fixed \x1b[0;30;47m ${audio.filename} \x1b[0m cover art issues")
    else:
        return

    # gets new image data
    img_data = img_byte_arr.getvalue()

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


def change_sample_rate(audio_path):
    # I've had issues with flac audios that have a higher sample rate than 44100Hz
    pass


def change_bit_depth(audio_path):
    # I've also had issues with flac audios that have a higher bit depth than 16 bits
    pass


def fix_flac(file):
    change_cover_size(file)
