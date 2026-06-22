import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile

import ffmpeg


def probe(audio_path: Path):
    try:
        return ffmpeg.probe(str(audio_path))
    except ffmpeg.Error as e:
        raise RuntimeError(f"ffprobe failed: {e.stderr.decode(errors='replace')[:300]}") from e


def run_ffmpeg(audio_path: Path, options: dict):
    suffix = audio_path.suffix
    with NamedTemporaryFile(dir=audio_path.parent, delete=False, suffix=suffix) as fp:
        tmp_output_file = fp.name

    audio_path_str = str(audio_path)

    try:
        input = ffmpeg.input(audio_path_str)
        ffmpeg.output(input, tmp_output_file, **options).overwrite_output().run()
    except ffmpeg.Error as e:
        err_msg = e.stderr.decode(errors="replace")[:300]
        # clean up temp file on failure
        Path(tmp_output_file).unlink(missing_ok=True)
        raise RuntimeError(f"ffmpeg failed on {audio_path.name}: {err_msg}") from e

    shutil.move(tmp_output_file, audio_path)


def convert_file(audio_path: Path, convert_to: str, delete_old_file=False):
    """Re-wrap audio into a different container. Keeps original unless delete_old_file=True."""
    options = {"c": "copy"}
    new_file_path = audio_path.with_suffix("." + convert_to)

    audio_path_str = str(audio_path)

    try:
        input = ffmpeg.input(audio_path_str)
        ffmpeg.output(input, str(new_file_path), **options).overwrite_output().run()
    except ffmpeg.Error as e:
        err_msg = e.stderr.decode(errors="replace")[:300]
        new_file_path.unlink(missing_ok=True)
        raise RuntimeError(f"ffmpeg conversion failed on {audio_path.name}: {err_msg}") from e

    if delete_old_file:
        print(f"    DELETE {audio_path.name} (converted to {new_file_path.name})")
        audio_path.unlink()
    else:
        print(f"    KEPT {audio_path.name} (converted copy at {new_file_path.name})")

    return new_file_path
