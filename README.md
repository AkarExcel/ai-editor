# AI Video Editor Workspace

Automated video editing pipeline for talking-to-camera / voiceover reels, implementing [style.md](style.md).

---

## Directory Structure
* **`raw/`**: Drop your unedited clips, screen recordings, and audio files here.
* **`references/`**: Study clips and downloaded reference reels.
* **`done/`**: Finished, color-graded, captioned, and mastered reels are exported here.

---

## Quick Start: Editing a Reel

To process a video from `raw/` into `done/`:

```powershell
# Basic edit (subtitles, punch-zooms, color grade, audio mastering)
.\.venv\Scripts\python edit.py raw\your_video.mp4

# Edit with aggressive breath and silence removal
.\.venv\Scripts\python edit.py raw\your_video.mp4 --cut-silence

# Custom output destination
.\.venv\Scripts\python edit.py raw\your_video.mp4 -o done\custom_name.mp4
```

---

## What the Pipeline Automates (per `style.md`)
1. **Word-Level Subtitles**: Extracted via `faster-whisper`, rendered centered at `y = 56%` with active spoken words highlighted in `#FFDE00` Gold and a 6px black outline.
2. **Camera Punch-In Zooms**: Alternates between `1.0x` and `1.18x` anchored on the speaker's eye-line every ~2.6s.
3. **Color Grading**: S-curve contrast boost (`+12%`), saturation (`+6%`), and neutral skin-tone balance.
4. **Audio Mastering**: 80Hz high-pass filter, 3.5kHz vocal presence boost, 3.5:1 dynamic compression, and EBU R128 loudness normalization to **`-14.0 LUFS`** (`True Peak: -1.0 dBFS`).
5. **Silence Trimming** (`--cut-silence`): Trims dead pauses > 120ms with 40ms pre-padding and 60ms post-padding.

---

## Voice Cloning & Voiceovers (KokoClone)

Generate voiceovers or clone your voice using [KokoClone](kokoclone/):

```powershell
# Text-to-Speech with Voice Clone:
.\.venv\Scripts\python clone_voice.py --mode tts --text "Your voiceover script here" --ref raw\your_voice.wav --out done\cloned_voiceover.wav

# Audio-to-Audio Voice Conversion (re-voice an existing recording):
.\.venv\Scripts\python clone_voice.py --mode convert --source raw\scratch_audio.wav --ref raw\target_voice.wav --out done\converted_voice.wav
```

---

## Installed Tools
* **FFmpeg**: Gyan Full Build with `libass` support (`ffmpeg-9.1-full_build`).
* **faster-whisper**: `1.2.1` in `.venv`.
* **KokoClone**: Zero-shot voice cloning and neural TTS (`kokoro-onnx` + `kanade-tokenizer`).
* **yt-dlp**: `2026.11.23` in `.venv`.
* **Remotion**: `@remotion/cli` `4.0.547`.
* **HyperFrames**: `hyperframes` `0.9.94`.
