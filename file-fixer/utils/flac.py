from utils.album_cover_fix import fix_album_art


def change_sample_rate(audio_path):
    # I've had issues with flac audios that have a higher sample rate than 44100Hz
    pass


def change_bit_depth(audio_path):
    # I've also had issues with flac audios that have a higher bit depth than 16 bits
    pass


def fix_flac(file):
    fix_album_art(file)
