"""Sound effect: describe the sound and its length."""

from tikiapi import make

make(
    "sound_effect",
    model="elevenlabs-sfx-v3",
    prompt="Waves roll onto a pebble beach, a wooden sign creaks in the wind, distant seagulls",
    duration=10,
)
