import io
import sys

from PIL import Image, UnidentifiedImageError


def edit_img(img_data: bytes, size: tuple[int, int]):
    try:
        img = Image.open(io.BytesIO(img_data))
    except UnidentifiedImageError:
        print("  WARN: could not decode cover image — skipping", file=sys.stderr)
        return None

    old_image_size = img.size
    old_image_format = img.format
    old_image_progression = img.info.get("progression", False)
    old_image_mode = img.mode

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

    if changes_required:
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format="JPEG", progressive=False, optimize=True)
        return img_byte_arr.getvalue()
    return None
