"""Text to speech: describe the voice in words, give every sentence its mood."""

import sys

from tikiapi import TikiError, call, download

# A cue in square brackets sets the mood of the sentence after it.
TEXT = "[warm] Welcome to the last beach bar before the ocean. [whispering] The locals keep it a secret. [laughing] Well, they used to."

try:
    speech = call("POST", "/audio/speech", headers={"Accept": "application/json"}, json={
        "model": "fish-audio-drama-3",
        "input": TEXT,
        "voice": "a relaxed man in his fifties, low voice, slow pace, a smile you can hear",
    })
except TikiError as error:
    sys.exit(f"Not made. {error}")

print(f"Saved {download(speech['url'], 'speech.mp3')} ({speech['characters']} characters, charged ${speech['charged']})")
