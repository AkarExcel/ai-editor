---
name: voice-clone
description: >-
  Generate zero-shot cloned voiceovers from text (--mode tts) or re-voice
  existing speech recordings (--mode convert) using KokoClone and
  clone_voice.py. Use when the user asks to clone a voice, generate an AI
  voiceover from a script, or convert scratch audio into a target voice.
---

# Voice Cloning & Voiceovers (KokoClone)

Use [clone_voice.py](../../../clone_voice.py) with the workspace Python environment (`.venv\Scripts\python.exe`) to synthesize cloned speech or convert existing audio.

## Prerequisites & Path Quirk

- Reference voice samples should be clean, dry speech `.wav` clips (roughly `3–10s`, minimal room noise/music).
- **Important path behavior:** [clone_voice.py](../../../clone_voice.py) calls `os.chdir` into `kokoclone/` before parsing CLI flags. Always pass **absolute paths** (or paths relative to `kokoclone/`, such as `..\raw\voice.wav` and `..\done\out.wav`) for `--ref`, `--source`, and `--out`.
- Supported `--lang` codes: `en`, `hi`, `fr`, `zh`, `it`, `pt`, `es`. (`ja` is unavailable on Windows unless `pyopenjtalk` is built with MSVC C++ build tools.)
- On first run, KokoClone downloads its ONNX/Kanade weights from Hugging Face automatically into `kokoclone/model/` and `kokoclone/voice/`.

## Workflows

### 1. Text-to-Speech Voice Clone (`--mode tts`)

```powershell
.\.venv\Scripts\python.exe clone_voice.py `
  --mode tts `
  --lang en `
  --text "Your voiceover script here" `
  --ref "c:\Users\E7\Videos\ai-editor\raw\your_voice.wav" `
  --out "c:\Users\E7\Videos\ai-editor\done\cloned_voiceover.wav"
```

### 2. Audio-to-Audio Voice Conversion (`--mode convert`)

```powershell
.\.venv\Scripts\python.exe clone_voice.py `
  --mode convert `
  --source "c:\Users\E7\Videos\ai-editor\raw\scratch_audio.wav" `
  --ref "c:\Users\E7\Videos\ai-editor\raw\target_voice.wav" `
  --out "c:\Users\E7\Videos\ai-editor\done\converted_voice.wav"
```

## Verification

After generation:
1. Confirm the output `.wav` exists and is non-empty.
2. Run `ffprobe` to verify sample rate, channels, and duration.
3. Measure loudness with `ffmpeg -i <out.wav> -filter_complex ebur128=peak=true -f null -` before mixing into a reel.
