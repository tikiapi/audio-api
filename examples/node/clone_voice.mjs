// Voice cloning: a text read in your own voice.
//
//   node clone_voice.mjs https://example.com/my-voice.mp3 "The words said in that recording"
//
// The recording: a public link to an MP3 or WAV up to 10 MB, one clear voice without music. The second argument is
// optional and makes the copy closer. Clone only your own voice, or one you have permission to use.

import { call, download } from "./tikiapi.mjs";

const [recording, words] = process.argv.slice(2);
if (!recording) {
  console.error('Usage: node clone_voice.mjs https://example.com/my-voice.mp3 "The words said in that recording"');
  process.exit(1);
}

const speech = await call(
  "POST",
  "/audio/speech",
  {
    model: "fish-audio-drama-3",
    input: "Hi, it's me. I never said this sentence, and it still sounds like my own voice.",
    reference_audio_url: recording,
    ...(words && { reference_text: words }),
  },
  { Accept: "application/json" },
);
console.log(`Saved ${await download(speech.url, "my-voice.mp3")} (charged $${speech.charged})`);
