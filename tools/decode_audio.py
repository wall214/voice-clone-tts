#!/usr/bin/env python3
"""Decode a base64-encoded audio file stored in this repository.

Usage: python3 tools/decode_audio.py <input.b64> <output.mp3|wav>
If ffmpeg is available and the output suffix is .wav while the input is MP3,
the file is converted to WAV automatically.
"""
import base64
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    raw = base64.b64decode(src.read_text())
    dst.parent.mkdir(parents=True, exist_ok=True)
    out = dst
    tmp = dst
    if dst.suffix.lower() == ".wav" and not raw[:4] == b"RIFF":
        tmp = dst.with_suffix(".tmp.mp3")
    tmp.write_bytes(raw)
    if tmp != dst and shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp),
                        "-ar", "44100", str(dst)], check=True)
        tmp.unlink()
    elif tmp != dst:
        os.replace(tmp, dst.with_suffix(".mp3"))
        dst = dst.with_suffix(".mp3")
        print("ffmpeg not found; saved as", dst)
    print("saved:", dst)


if __name__ == "__main__":
    main()
