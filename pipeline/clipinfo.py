"""Report on a video clip and compress it if it is too big.

usage: python -m pipeline.clipinfo <input video> <output video>
Prints one line of JSON describing the clip.
"""
import json
import subprocess
import sys
from typing import Any


def compress_cmd(src: str, out: str, width: int) -> list[str]:
     if width > 1280:
            scale = "scale=1280:-2"
     else:
        scale = "scale=iw:ih"
        command = ["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", scale,
                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
                   "-c:a", "aac", "-b:a", "128k", out] 
     return command
def clip_shape(width: int, height: int) -> str:
    if width > height:
            return "landscape"
    elif height > width:
            return "portrait"
    else:
            return "square"
def mb_per_minute(size_mb: float, seconds: float) -> float:
    return size_mb / (seconds / 60)
def megabytes(size_bytes: int) -> float:
    return size_bytes / 1000000
def probe(src: str) -> dict[str, Any]:
    result = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height:format=duration,size",
             "-of", "json", src],
            check=True, 
            capture_output=True,
            text=True,
        )
    data: dict[str, Any] = json.loads(result.stdout)
    return data
def main(src: str, out: str) -> None:
    data = probe(src)
    width = int(data["streams"][0]["width"])
    height = int(data["streams"][0]["height"])
    seconds = float(data["format"]["duration"])
    size_mb = megabytes(int(data['format']['size']))
    rate = mb_per_minute(size_mb, seconds)
    shape = clip_shape(width, height)
    info = {
        "width": width,
        "height": height,
        "seconds": round(seconds, 1),
        "size_mb": round(size_mb, 1),
        "mb_per_minute": round(rate, 1),
        "shape": shape,
    }
    if rate <= 60:
        info["compressed"] = False
        print(json.dumps(info))
        return
    


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
