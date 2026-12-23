// Speech to text: subtitles from a recording.
//
//   node transcribe.mjs interview.mp3
//
// Without a file it reads speech.mp3, which speech.mjs makes.

import { existsSync } from "node:fs";
import { readFile, writeFile } from "node:fs/promises";
import { basename } from "node:path";
import { call } from "./tikiapi.mjs";

const path = process.argv[2] ?? "speech.mp3";
if (!existsSync(path)) {
  console.error(`There is no ${path} here. Run speech.mjs first, or give the name of your file.`);
  process.exit(1);
}

const form = new FormData();
form.set("model", "whisper-large-v3");
form.set("response_format", "srt"); // also "json", "verbose_json" (with the time of every sentence), "text" and "vtt"
form.set("file", new Blob([await readFile(path)]), basename(path));

const subtitles = await call("POST", "/audio/transcriptions", form);
const out = path.replace(/\.\w+$/, "") + ".srt";
await writeFile(out, subtitles);
console.log(subtitles);
console.log("Saved", out);
