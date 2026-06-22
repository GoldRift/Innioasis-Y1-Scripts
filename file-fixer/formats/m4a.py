from pathlib import Path

from file_edit_utils.ffmpeg import convert_file, probe, run_ffmpeg
from formats.flac import fix_flac


# useful for Dolby Atmos music which has flac codec inside m4a container
def convert_to_flac(audio_path: Path):
    try:
        file_info = probe(audio_path)
    except Exception as e:
        print(f"  WARN: probe failed for {audio_path.name} — {e}", file=sys.stderr)
        return

    file_codec_name = file_info["streams"][0]["codec_name"]

    if file_codec_name.lower() != "flac":
        print(f"  SKIP {audio_path.name}: codec is {file_codec_name}, not flac")
        return

    print(f"  EXTRACT {audio_path.name}: flac codec in m4a container → converting")
    new_file_path = convert_file(audio_path, convert_to="flac", delete_old_file=True)
    fix_flac(new_file_path)


def fix_m4a(audio_path: Path):
    try:
        convert_to_flac(audio_path)
    except Exception as e:
        print(f"  WARN: m4a fix failed for {audio_path.name} — {e}", file=sys.stderr)
