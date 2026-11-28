from pipeline.clipinfo import clip_shape, mb_per_minute, compress_cmd
def test_shape() -> None:
    assert clip_shape(1920, 1080) == 'landscape'
    assert clip_shape(1080, 1920) == 'portrait'
def test_mb_per_minute() -> None:
    assert mb_per_minute(30.0, 30.0) == 60.0
def compress_cmd(src: str, out: str, width: int) -> list[str]:
    if width > 1280:
        scale = "scale=1280:-2"
    else:
        scale = "scale=iw:ih"
    command = ["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", scale,
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
               "-c:a", "aac", "-b:a", "128k", out]
    return command       