"""Report on a video clip and compress it if it is too big.

usage: python -m pipeline.clipinfo <input video> <output video>
Prints one line of JSON describing the clip.
"""
import json
import subprocess
import sys


def main(src: str, out: str) -> None:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height:format=duration,size",
         "-of", "json", src],
        capture_output=True,
        text=True,
    )
    data = json.loads(result.stdout)
    width = int(data["streams"][0]["width"])
    height = int(data["streams"][0]["height"])
    seconds = float(data["format"]["duration"])
    size_mb = int(data["format"]["size"]) / 1000000
    rate = size_mb / (seconds / 60)
    if width > height:
        shape = "landscape"
    elif height > width:
        shape = "portrait"
    else:
        shape = "square"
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
    if width > 1280:
        scale = "scale=1280:-2"
    else:
        scale = "scale=iw:ih"
    command = ["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", scale,
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
               "-c:a", "aac", "-b:a", "128k", out]
    subprocess.run(command, check=True)
    info["compressed"] = True
    print(json.dumps(info))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
