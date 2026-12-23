"""Voice cloning: a text read in your own voice.

    python clone_voice.py https://example.com/my-voice.mp3 "The words said in that recording"

The recording: a public link to an MP3 or WAV up to 10 MB, one clear voice without music. The second argument is optional
and makes the copy closer. Clone only your own voice, or one you have permission to use.
"""

import sys

from tikiapi import TikiError, call, download

if len(sys.argv) < 2:
    sys.exit(__doc__)

order = {
    "model": "fish-audio-drama-3",
    "input": "Hi, it's me. I never said this sentence, and it still sounds like my own voice.",
    "reference_audio_url": sys.argv[1],
}
if len(sys.argv) > 2:
    order["reference_text"] = sys.argv[2]

try:
    speech = call("POST", "/audio/speech", headers={"Accept": "application/json"}, json=order)
except TikiError as error:
    sys.exit(f"Not made. {error}")

print(f"Saved {download(speech['url'], 'my-voice.mp3')} (charged ${speech['charged']})")
