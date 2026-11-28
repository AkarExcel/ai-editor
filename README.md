# AI Video Editor Workspace

Automated video editing pipeline for talking-to-camera and voiceover reels, with swappable style guides ([style.md](style.md) and [style-2.md](style-2.md)) and project-local agent skills in [.agents/skills/](.agents/skills/).

---

## Setup & Installation

Run the setup script from the repository root (PowerShell on Windows):

```powershell
.\setup.ps1
```

Or install components step by step:

1. **Create working directories:**
   ```powershell
   New-Item -ItemType Directory -Force -Path raw, references, done
   ```
2. **Install FFmpeg (Gyan Full Build with `libass`) & Node.js LTS:**
   ```powershell
   winget install --id Gyan.FFmpeg -e --source winget
   winget install --id OpenJS.NodeJS.LTS -e --source winget
   ```
3. **Create `.venv` (Python 3.12) and install Python dependencies:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python -m pip install -r requirements.txt
   ```
   *(Note: `av<17` is pinned in `requirements.txt` for compatibility with `faster-whisper==1.2.1`.)*
4. **Install KokoClone (`kokoclone/`):**
   ```powershell
   git clone https://github.com/Ashish-Patnaik/kokoclone.git kokoclone
   .\.venv\Scripts\python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
   .\.venv\Scripts\python -m pip install soundfile huggingface_hub gradio kokoro-onnx "misaki[en,zh]" git+https://github.com/frothywater/kanade-tokenizer
   ```
5. **Install Node dependencies (Remotion & HyperFrames):**
   ```powershell
   npm ci
   ```
6. **Agent skills (`.agents/skills/`):**
   Custom project skills (`edit`, `voice-clone`, `study-style`) and the Remotion + HyperFrames skills are committed under `.agents/skills/` (tracked in `skills-lock.json`). To re-sync external skills from `skills-lock.json`, run:
   ```powershell
   npx --yes skills@1.7.0 experimental_install -y
   ```

---

## Agent Skills (`.agents/skills/`)

* **`/edit`** ([.agents/skills/edit/SKILL.md](.agents/skills/edit/SKILL.md)): Style-swappable reel editing workflow (`style.md`, `style-2.md`, or any custom `style-*.md`). Runs `faster-whisper` word timestamps, asks about doubtful words before rendering subtitles, checks cut points by audio level (keeping the last good take, meaning pauses, breaths, and word endings at `1.0x` voice speed), mixes `references/music.mp3` quietly if present, improves color grading, exports `1080x1920` drafts to `done/draft-v1.mp4` + `done/edit-notes.md`, and iterates (`draft-v2.mp4`, `draft-v3.mp4`, ...).
* **`/voice-clone`** ([.agents/skills/voice-clone/SKILL.md](.agents/skills/voice-clone/SKILL.md)): Text-to-speech cloning and audio-to-audio voice conversion via `clone_voice.py`.
* **`/study-style`** ([.agents/skills/study-style/SKILL.md](.agents/skills/study-style/SKILL.md)): Analyzes reference reels in `references/` to produce new swappable `style-*.md` files.
* **Remotion & HyperFrames skills**: `remotion-best-practices` (+ 13 Remotion sub-skills), `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, and `remotion-to-hyperframes`.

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
