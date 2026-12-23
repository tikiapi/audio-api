"""Speech to text: subtitles from a recording.

    python transcribe.py interview.mp3

Without a file it reads speech.mp3, which speech.py makes.
"""

import sys
from pathlib import Path

from tikiapi import TikiError, call

path = Path(sys.argv[1] if len(sys.argv) > 1 else "speech.mp3")
if not path.exists():
    sys.exit(f"There is no {path} here. Run speech.py first, or give the name of your file.")

try:
    with path.open("rb") as file:
        # Also "json", "verbose_json" (with the time of every sentence), "text" and "vtt".
        subtitles = call("POST", "/audio/transcriptions", data={"model": "whisper-large-v3", "response_format": "srt"}, files={"file": file})
except TikiError as error:
    sys.exit(f"Not made. {error}")

path.with_suffix(".srt").write_text(subtitles, encoding="utf-8")
print(subtitles)
print("Saved", path.with_suffix(".srt"))
