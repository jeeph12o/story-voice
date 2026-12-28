---
name: story-voice
description: Generate story voiceovers with Gemini Knox or In This Town AI, compare narrator voices and pacing, or prepare supplied or local speech for a video.
---

# Story voice

Default: Gemini Knox, faster take, English. Use plain script punctuation, natural playback speed and no added emphasis or pause tags. Allow per-request overrides. Change saved defaults only on explicit instruction.

For a story and narration request, use [tiktok-storyteller](https://github.com/jeeph12o/tiktok-storyteller) if installed to write the story first. Read only the selected spoken lines. Keep alternate hooks, timing notes and stage directions out of the recording. Keep sensitive text local and get approval before cloud submission or paid generation.

1. Use the requested script or write a short script for the given topic. If neither is available, ask for the text or topic. Preserve supplied wording unless editing is requested. For a voice test without a topic use: “The battery is full. So why is the bulb dark? Watch what happens when I close the switch.” For comparisons keep the words identical and label each take.
2. Choose the requested route. A silent request skips synthesis. For supplied narration, keep the original intact and work locally on a copy. For explicitly local speech, use an installed TTS voice (Windows System.Speech with Microsoft David Desktop if available). For Classic-style local playback, use FFmpeg asetrate at 1.3 times the actual sample rate followed by aresample=44100. Label the local voice accurately. Never switch providers silently.
3. For Gemini, resolve [scripts/gemini_tts.py](scripts/gemini_tts.py) from this skill's base directory. Set `$helper` to that path, `$scriptPath` to the UTF-8 transcript and `$outputPath` to a fresh WAV path in the project's `voiceovers` folder. Use Python 3.10+ with `GEMINI_API_KEY` supplied through the environment. Never display the key. Adapt this PowerShell example for the host shell. Gemini captions require separate alignment. Continue to step 5.

   ```powershell
   python "$helper" --model gemini-3.8-flash-tts --voice en-us-knox --style "deadpan, dry, darkly playful, crisp, warm, storyteller" --text-file "$scriptPath" --out "$outputPath"
   ```

4. For In This Town AI or an explicit Classic, Emma, Kid or Grandpa request, use the browser skill at https://inthistown.io/in-this-town-ai-voice. Default website settings: Classic (fast), Classic (viral) pace. Inspect the free allowance, enter only non-sensitive narration, and verify narrator, pace (Normal, Classic or Faster) and word count. Ask before sign-in, payment, splitting a script or switching providers. Click Make the voice once. Check the result before retrying after a timeout. Save the MP3 and available word-timed SRT under a fresh name in the project's `voiceovers` folder. If download fails, use the player's own media source for that take. Website audio already includes the selected speed.
5. Decode with FFmpeg to check for errors and silence, measure duration with ffprobe and check subtitle times against the final audio. Report any missing captions or timing mismatch. Return playable links, actual narrator, pace and duration. For a combined video request, pass these assets and measured timing to the video workflow. For voice-only requests leave existing videos and all other skills untouched.

For a combined animation request, pass the selected take, script, duration and any verified subtitles to [jeeph-packs](https://github.com/jeeph12o/jeeph-packs). Reuse any loaded skills and completed work. If a provider, companion or check is unavailable, name the gap, offer setup guidance and return available assets. Mark any unmeasured duration as an estimate.

Examples: `@story-voice Read this: What makes a battery work?` · `@story-voice Use Emma at Normal pace for a 10-second introduction to gravity.` · `@story-voice @jeeph-packs Make a narrated short about the water cycle.`
