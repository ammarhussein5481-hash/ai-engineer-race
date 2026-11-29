from pipeline.clipinfo import clip_shape, compress_cmd, mb_per_minute


def test_shape() -> None:
    assert clip_shape(1920, 1080) == "landscape"
    assert clip_shape(1080, 1920) == "portrait"


def test_mb_per_minute() -> None:
    assert mb_per_minute(30.0, 30.0) == 60.0


def test_compress_cmd_scales_wide_video() -> None:
    cmd = compress_cmd(
        "in.mp4", "out.mp4", 1920, max_width=1280, crf=26, audio_bitrate="128k"
    )
    assert "scale=1280:-2" in cmd
    assert cmd[-1] == "out.mp4"