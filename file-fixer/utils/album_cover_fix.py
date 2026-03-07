import io

from PIL import Image


def edit_img(img_data: bytes, size: tuple):
    # NOTE/TODO: use ffmpeg.probe to check the img properties, then it wouldn't have to load the img
    # I mean it should be fine I think

    img = Image.open(io.BytesIO(img_data))

    # old image properties
    old_image_size = img.size
    old_image_format = img.format
    old_image_progression = img.info.get("progression", False)
    old_image_mode = img.mode

    # variable to check if any change is actually required
    changes_required = False

    if old_image_size[0] > size[0] or old_image_size[1] > size[1]:
        img.thumbnail(size, Image.Resampling.LANCZOS)
        changes_required = True
    if old_image_format != "JPEG":
        if old_image_mode in ("RGBA", "LA"):
            img = img.convert("RGB")
        changes_required = True
    if old_image_progression:
        changes_required = True

    # applies changes if any required
    if changes_required:
        # new image buffer
        img_byte_arr = io.BytesIO()

        img.save(img_byte_arr, format="JPEG", progressive=False, optimize=True)
        return img_byte_arr.getvalue()
    return None
