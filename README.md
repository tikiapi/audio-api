<p align="center"><a href="https://tikiapi.com/models/fish-audio-drama-3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp"><img src="assets/banner-light.webp" alt="Fish Audio, ElevenLabs and Whisper API on TikiAPI: Speech, effects, transcripts" width="100%"></picture></a></p>

<h1 align="center">Fish Audio, ElevenLabs and Whisper API</h1>

<p align="center"><b>A 1,000-character text read aloud: $0.03. A 10-second sound effect: $0.025. An hour of speech written down: $0.24.</b><br>Working examples in Python and Node.js: a text read aloud in the voice you describe, your own voice cloned from a recording, a sound effect, and subtitles from a file.</p>

<p align="center">
<a href="https://tikiapi.com/dashboard/keys"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-key-dark.webp"><img src="assets/button-key-light.webp" alt="Get an API key" width="188"></picture></a>
<a href="https://tikiapi.com/docs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-docs-dark.webp"><img src="assets/button-docs-light.webp" alt="Read the docs" width="188"></picture></a>
</p>

## Price

| Model | Model id | What you get | Example | Rate |
| --- | --- | --- | --- | --- |
| **Fish Audio Drama 3** | `fish-audio-drama-3` | A text read aloud, also in a cloned voice | 1,000 characters: **$0.03** | $30 / 1M characters |
| **ElevenLabs Sound Effects v3** | `elevenlabs-sfx-v3` | A sound effect or ambience | 10 seconds: **$0.025** | $0.15 / min |
| **Whisper Large v3** | `whisper-large-v3` | A transcript or subtitles | One hour: **$0.24** | $0.004 / min |

No subscription, and the balance never expires. $5 unlocks every model.

## Quick start

**1. Get a key.** [Create an account](https://tikiapi.com/login) and [make a key](https://tikiapi.com/dashboard/keys). A test key (`tk_test_…`) is free and returns sample results, so you can build everything before you spend anything.

**2. Run an example.**

```bash
git clone https://github.com/tikiapi/audio-api
cd audio-api
export TIKIAPI_KEY=tk_live_...

# Python 3.9 or newer
pip install -r requirements.txt
python examples/python/speech.py

# or Node.js 18 or newer, nothing to install
node examples/node/speech.mjs
```

<details>
<summary><b>One request with plain cURL</b></summary>

```bash
# Text to speech: the answer has a link to the MP3
curl https://api.tikiapi.com/v1/audio/speech \
  -H "Authorization: Bearer $TIKIAPI_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "fish-audio-drama-3", "input": "[warm] Hello from the beach bar.", "voice": "a calm narrator with a low voice"}'

# Speech to text: subtitles from a file
curl https://api.tikiapi.com/v1/audio/transcriptions \
  -H "Authorization: Bearer $TIKIAPI_KEY" \
  -F model=whisper-large-v3 \
  -F response_format=srt \
  -F file=@recording.mp3
```

</details>

## Examples

| Example | Code | One run |
| --- | --- | --- |
| **Text to speech**<br>Describe the voice in words, give every sentence its mood | [Python](examples/python/speech.py) · [Node.js](examples/node/speech.mjs) | About $0.0045 |
| **Voice cloning**<br>Your own voice from a short recording: pass its link | [Python](examples/python/clone_voice.py) · [Node.js](examples/node/clone_voice.mjs) | About $0.0045 |
| **Sound effect**<br>Describe the sound and its length | [Python](examples/python/sound_effect.py) · [Node.js](examples/node/sound_effect.mjs) | $0.025 |
| **Speech to text**<br>Subtitles (SRT) from an audio or video file on your disk | [Python](examples/python/transcribe.py) · [Node.js](examples/node/transcribe.mjs) | $0.004 a minute |
| **Webhook**<br>A signed call to your server when an order is ready | [Python](examples/python/webhook.py) · [Node.js](examples/node/webhook.mjs) | Free |
| **Client**<br>Price, order, wait, save: one small file to copy into your project | [Python](examples/python/tikiapi.py) · [Node.js](examples/node/tikiapi.mjs) | |

Clone only your own voice, or one you have permission to use.

## What you can send

**Text to speech:** `POST /v1/audio/speech`

| Field | Type | Required | Value |
| --- | --- | --- | --- |
| `model` | string | Yes | fish-audio-drama-3 |
| `input` | string | Yes | The text to read, up to 4,096 characters. A cue in square brackets sets the mood of the sentence after it: `[whispering] It's here.` |
| `voice` | string | No | How it sounds, in your own words: `a warm, amused British narrator`. Up to 500 characters. |
| `reference_audio_url` | string | No | A recording to clone the voice from: a public https link to an MP3 or WAV, up to 10 MB. |
| `reference_text` | string | No | What is said in that recording. It makes the copy closer. |

The answer has `url`, `duration` and `charged`. Ask with `Accept: audio/mpeg` to get the MP3 itself; OpenAI's SDKs do that for you.

**Sound effects:** `POST /v1/generations`

| Field | Type | Required | Value |
| --- | --- | --- | --- |
| `model` | string | Yes | elevenlabs-sfx-v3 |
| `prompt` | string | Yes | The sound, described: what makes it, where, how close. |
| `duration` | integer | No | Length in seconds, 1 to 30. You pay by the second. |

**Speech to text:** `POST /v1/audio/transcriptions`

| Field | Type | Required | Value |
| --- | --- | --- | --- |
| `model` | string | Yes | whisper-large-v3 |
| `file` | file | Yes | The recording as a form field: MP3, WAV, M4A, FLAC, OGG, MP4 or MOV, up to 25 MB and 120 minutes. Or send JSON with a public link in `url`. |
| `language` | string | No | The code of the language, for example `en`. Without it the model finds it out. |
| `response_format` | string | No | `json` (default), `verbose_json` with the time of every sentence, `text`, `srt` or `vtt`. |
| `timestamp_granularities` | string[] | No | Add `word` with `verbose_json` to get the time of every word. |

## Use it from Claude Code, Codex or Cursor

Connect the MCP server once and ask in plain words. You sign in in the browser, so there is no key to copy.

```bash
# Claude Code: then run /mcp and sign in
claude mcp add --transport http tikiapi https://mcp.tikiapi.com/mcp

# Codex
codex mcp add tikiapi --url https://mcp.tikiapi.com/mcp
codex mcp login tikiapi
```

Cursor: add this to `~/.cursor/mcp.json`.

```json
{ "mcpServers": { "tikiapi": { "url": "https://mcp.tikiapi.com/mcp" } } }
```

Then ask:

> Read this script aloud in a calm, warm voice and add a sound of waves behind it. Show me the price first.

## Errors worth handling

Every error has the same shape: `{ "error": { "code", "message", "retryable", "request_id" } }`. Branch on `code`.

| Code | What to do |
| --- | --- |
| `insufficient_balance` | The balance doesn't cover the order. `top_up_url` in the error leads to the top-up page |
| `rate_limited`, `too_many_concurrent_jobs` | Wait for the seconds in `Retry-After`, or send `queue: true` to let the order wait its turn |
| `invalid_parameter` | `path` names the field and `hint` says what is expected |
| `content_refused`, `input_refused` | The model refused the prompt or a file. Change it before you send it again |
| `bad_input_file` | The link must be public and lead straight to the file |
| `provider_busy`, `timed_out` | Send the order again in a few minutes |

[All error codes](https://tikiapi.com/docs/errors)

## Questions

**Does it work with the OpenAI SDK?**<br>
Yes, speech and transcripts do: set the base URL to `https://api.tikiapi.com/v1` and use your TikiAPI key. `voice` is a description in your own words instead of a name from a list.

**How do I get subtitles for a video?**<br>
Send the MP4 or MOV itself with `response_format` set to `srt` or `vtt`. A file over 25 MB: send its sound track only.

**How long are the files kept?**<br>
Speech and sound effects stay at their links for 30 days. Save the file, not the link.

## The same key works for

<p align="center">
<a href="https://github.com/tikiapi/seedance-2.6-api"><img src="assets/more/seedance-2.6-api.webp" alt="Seedance 2.6 API" width="132"></a>
<a href="https://github.com/tikiapi/wan-3.0-api"><img src="assets/more/wan-3.0-api.webp" alt="Wan 3.0 API" width="132"></a>
<a href="https://github.com/tikiapi/kling-4.5-api"><img src="assets/more/kling-4.5-api.webp" alt="Kling 4.5 API" width="132"></a>
<a href="https://github.com/tikiapi/nano-banana-3-api"><img src="assets/more/nano-banana-3-api.webp" alt="Nano Banana 3 API" width="132"></a>
<a href="https://github.com/tikiapi/gemini-omni-api"><img src="assets/more/gemini-omni-api.webp" alt="Gemini Omni 1.2 Flash API" width="132"></a>
<a href="https://github.com/tikiapi/magi-2-api"><img src="assets/more/magi-2-api.webp" alt="MAGI-2 API" width="132"></a>
<a href="https://github.com/tikiapi/happywan-api"><img src="assets/more/happywan-api.webp" alt="HappyWan API" width="132"></a>
<a href="https://github.com/tikiapi/muse-api"><img src="assets/more/muse-api.webp" alt="Muse Video 2 and Muse Image 2 API" width="132"></a>
<a href="https://github.com/tikiapi/gpt-image-api"><img src="assets/more/gpt-image-api.webp" alt="GPT Image 2.6 API" width="132"></a>
<a href="https://github.com/tikiapi/seedream-api"><img src="assets/more/seedream-api.webp" alt="Seedream 5.5 and 5.0 API" width="132"></a>
<a href="https://github.com/tikiapi/suno-api"><img src="assets/more/suno-api.webp" alt="Suno V6 API" width="132"></a>
<a href="https://github.com/tikiapi/llm-api"><img src="assets/more/llm-api.webp" alt="Claude, GPT, Gemini, Kimi, GLM and Grok API" width="132"></a>
</p>

[All models and prices](https://tikiapi.com/models) · [Docs](https://tikiapi.com/docs) · [Skills for AI agents](https://github.com/tikiapi/skills) · [Status](https://status.tikiapi.com) · [support@tikiapi.com](mailto:support@tikiapi.com)

<sub>The code is under the [MIT licence](LICENSE). The models belong to their makers, and so do their names. TikiAPI is an independent service, not affiliated with Fish Audio, ElevenLabs or OpenAI. The golden Tiki was drawn with Nano Banana 3 on TikiAPI.</sub>
