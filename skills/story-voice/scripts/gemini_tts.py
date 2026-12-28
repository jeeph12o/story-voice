"""Send one approved transcript to Gemini and save a fresh WAV."""

import argparse
import base64
import io
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import wave


def audio_parts(value):
    if isinstance(value, list):
        for item in value:
            yield from audio_parts(item)
    elif isinstance(value, dict):
        mime = value.get("mime_type") or value.get("mimeType") or ""
        if isinstance(value.get("data"), str) and (
            value.get("type") == "audio" or mime.startswith("audio/")
        ):
            yield base64.b64decode(value["data"], validate=True), mime
        for item in value.values():
            yield from audio_parts(item)


def wav_bytes(response):
    parts = list(audio_parts(response))
    if len(parts) != 1 or not parts[0][0]:
        raise SystemExit("Expected one nonempty audio take from Gemini.")
    raw, mime = parts[0]
    if raw[:4] == b"RIFF" and raw[8:12] == b"WAVE":
        with wave.open(io.BytesIO(raw)) as audio:
            size = audio.getnframes()
            if not size or len(audio.readframes(size)) != size * audio.getsampwidth() * audio.getnchannels():
                raise SystemExit("Incomplete WAV returned by Gemini.")
        return raw
    # Gemini's raw speech output is mono, signed 16-bit PCM at 24 kHz.
    if mime.split(";")[0].lower() not in ("audio/l16", "audio/pcm") or len(raw) % 2:
        raise SystemExit("Expected WAV or 16-bit PCM speech.")
    buf = io.BytesIO()
    with wave.open(buf, "wb") as audio:
        audio.setparams((1, 2, 24000, 0, "NONE", ""))
        audio.writeframes(raw)
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text-file", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--model", default="gemini-3.8-flash-tts")
    parser.add_argument("--voice", default="en-us-knox")
    parser.add_argument("--style", default="")
    args = parser.parse_args()
    if args.out.exists() or args.out.suffix.lower() != ".wav":
        parser.error("Choose a new .wav output path.")
    text = args.text_file.read_text(encoding="utf-8-sig").strip()
    if not text:
        parser.error("The transcript is empty.")
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        parser.error("Configure GEMINI_API_KEY in the environment.")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    part = {"type": "text", "text": text}
    if args.style:
        part["annotations"] = [{"type": "speech_metadata", "style": args.style}]
    body = {
        "model": args.model,
        "input": [{"type": "user_input", "content": [part]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": args.voice}]},
    }
    request = Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    try:
        with urlopen(request, timeout=240) as response:
            data = wav_bytes(json.load(response))
    except HTTPError as exc:
        raise SystemExit(f"Gemini returned HTTP {exc.code}. Check access, model and quota.")
    except (OSError, ValueError, wave.Error, EOFError):
        raise SystemExit("Could not retrieve valid speech. Check the request before retrying.")
    with args.out.open("xb") as output:
        output.write(data)
    print(f"Saved {args.out} ({args.model}, {args.voice})")


if __name__ == "__main__":
    main()
