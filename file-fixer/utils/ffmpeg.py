import shutil
import subprocess
import tempfile

# maybe keep mutagen to edit image covers because it is faster, and use ffmpeg for other stuff
# keep the functions here for reference
# we can use mutagen to identify the file properties and change it with ffmpeg or something


def ffmpeg_starter(file):
    cmd = ["ffmpeg", "-v", "quiet", "-i", str(file)]
    return cmd


def get_cover_bytes(file):
    cmd = ffmpeg_starter(file)
    cmd += [
        "-map",
        "0:v:0",  # select first video stream (cover art)
        "-c:v",
        "copy",  # copy without re-encoding
        "-f",
        "image2pipe",
        "pipe:1",  # output to pipe, so we can copy the result
    ]

    result = subprocess.run(cmd, capture_output=True, text=False)
    if result.returncode != 0 or not result.stdout:
        return False
    return result.stdout


def embed_cover_as_front(file, cover_bytes):
    suffix = file.suffix

    # creates a temp file that ffmpeg can replace
    with tempfile.NamedTemporaryFile(
        dir=file.parent, suffix=suffix, delete=False
    ) as tmp:
        tmp_path = tmp.name

    cmd = ffmpeg_starter(file)
    remove_other_imgs = cmd
    remove_other_imgs += ["-y", "-map", "0:a", "-c", "copy", tmp_path]

    subprocess.run(remove_other_imgs)  # first removes other imgs in file
    shutil.move(tmp_path, file)  # replace original with the imgs removed

    # this cmd embeds new img
    cmd += [
        "-y",  # replaces temp file
        "-i",
        "pipe:0",  # new cover from stdin
        "-map",
        "0",  # keep only audio streams
        "-map",
        "1",  # add new cover
        "-c",
        "copy",  # copy audio without reencoding
        "-metadata:s:v",
        "title=Album cover",
        "-metadata:s:v",
        "comment=Cover (front)",
        "-disposition:v",
        "attached_pic",
        tmp_path,
    ]

    subprocess.run(cmd, input=cover_bytes, check=True)  # adds new img
    shutil.move(tmp_path, file)  # replace original again
    return 0
