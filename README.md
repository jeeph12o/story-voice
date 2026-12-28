# Story Voice

**[Download v1.0.0](https://github.com/jeeph12o/story-voice/releases/download/v1.0.0/story-voice-v1.0.0.zip)** · [Voice setup](#choose-a-voice) · [TikTok Storyteller](https://github.com/jeeph12o/tiktok-storyteller) · [Jeeph Packs](https://github.com/jeeph12o/jeeph-packs)

Record a script with a synthetic narrator, compare two readings of the same line or prepare an existing take for animation. Story Voice saves takes under `voiceovers/` in your project and reports the narrator, pace, measured duration and available captions.

## Install

1. Extract the ZIP. Copy [`skills/story-voice/`](skills/story-voice/) with its `scripts/` folder into your project's `.opencode/skills/` or your global `~/.config/opencode/skills/`. See [OpenCode skills](https://opencode.ai/docs/skills/).
2. Install [FFmpeg](https://ffmpeg.org/download.html) with `ffprobe` on your PATH for playback checks and timing.
3. Try a line with an installed local voice:

```text
@story-voice Use a local voice to read: The message arrived at midnight.
It was my voice. The timestamp was tomorrow. Measure the recording.
```

## Choose a voice

| Route | Setup and output |
| --- | --- |
| Local or supplied audio | Request an installed system voice or provide a recording. The skill works on a copy of supplied audio. |
| Gemini Knox (default) | Install [Python](https://www.python.org/downloads/) 3.10+ and configure `GEMINI_API_KEY` privately in OpenCode's environment using [Google's setup guide](https://ai.google.dev/gemini-api/docs/api-key). The [included helper](skills/story-voice/scripts/gemini_tts.py) requests a WAV using `gemini-3.8-flash-tts` and `en-us-knox`. Availability depends on your account. Captions require separate alignment. |
| In This Town AI | Use the OpenCode desktop browser for [Classic, Emma, Kid or Grandpa](https://inthistown.io/in-this-town-ai-voice). Save the MP3 and word-timed SRT when available. |

Cloud providers receive the script and may charge for synthesis. Check their terms and keep sensitive text local. Keep keys outside prompts, files in the repository and command arguments.

## From script to animation

Start with a script of your own or ask `@tiktok-storyteller` for a story. Have `@story-voice` read just the selected lines. Then ask `@jeeph-packs` to time the poses and cuts to the recording. Both companion skills install separately.
