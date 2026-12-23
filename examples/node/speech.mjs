// Text to speech: describe the voice in words, give every sentence its mood.

import { call, download } from "./tikiapi.mjs";

// A cue in square brackets sets the mood of the sentence after it.
const TEXT = "[warm] Welcome to the last beach bar before the ocean. [whispering] The locals keep it a secret. [laughing] Well, they used to.";

const speech = await call(
  "POST",
  "/audio/speech",
  { model: "fish-audio-drama-3", input: TEXT, voice: "a relaxed man in his fifties, low voice, slow pace, a smile you can hear" },
  { Accept: "application/json" },
);
console.log(`Saved ${await download(speech.url, "speech.mp3")} (${speech.characters} characters, charged $${speech.charged})`);
