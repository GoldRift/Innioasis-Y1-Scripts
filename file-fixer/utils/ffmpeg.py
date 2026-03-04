def ffmpeg_starter(file):
    cmd = ["ffmpeg", "-v", "quiet", "-i", str(file)]
    return cmd
