---
name: study-style
description: >-
  Download and analyze reference reels in references/ (scene cuts, pacing/WPM,
  pauses, subtitle placement/colors, luminance/color grade, and EBU R128 audio
  loudness) to create or update swappable style guides like style.md and
  style-2.md. Use when the user provides a reference video or URL to study.
---

# Study Reference Reels & Author Style Guides

Analyze reference videos in `references/` using the workspace Python analysis tools and FFmpeg, then distill measurable metrics into a swappable `style-<n>.md` guide in the workspace root.

## Tools Available

- **Download references:** `.\.venv\Scripts\yt-dlp.exe -o "references/%(id)s.%(ext)s" <URL>`
- **Transcript, WPM, scene cuts, silence detection:** [analyze_reels.py](../../../analyze_reels.py)
- **Audio loudness (`ebur128`), luminance, first-3s hook density:** [detailed_study.py](../../../detailed_study.py)
- **Speech vs music ducking RMS:** [analyze_audio_detailed.py](../../../analyze_audio_detailed.py)
- **Frame-by-frame motion & subtitle pixel detection:** [inspect_motion.py](../../../inspect_motion.py), [inspect_subtitles.py](../../../inspect_subtitles.py)

> **Note:** [analyze_reels.py](../../../analyze_reels.py) and [detailed_study.py](../../../detailed_study.py) hardcode `FFMPEG_PATH` / `FFPROBE_PATH` to `C:\Users\there\...`. When running custom analysis or updating those scripts, resolve `ffmpeg` / `ffprobe` from `PATH`.

## Workflow

1. **Acquire & Probe:** Place or download the reference video into `references/` and probe stream specs (`ffprobe -v error -show_entries format=duration,bit_rate:stream=width,height,r_frame_rate,codec_name -of json <file>`).
2. **Acoustic & Pacing Metrics:**
   - Transcribe with `faster-whisper` (`word_timestamps=True`) to measure WPM, hook word count (`0–3s`), lead-in delay, and pause durations.
   - Measure `ebur128` integrated LUFS, LRA, True Peak, and speech-vs-music ducking delta.
3. **Visual & Subtitle Inspection:**
   - Extract hook frames (`fps=2` for `0–3.2s`) and body frames (`fps=0.5` or scene-cut frames) and visually inspect framing, zoom alternation, transitions, graphics, color palette/luminance, and subtitle/typography styling.
4. **Write Swappable Style Guide:**
   - Save as `style-<n>.md` (e.g., `style-3.md`) in the workspace root without overwriting existing `style*.md` files unless asked.
   - Include concrete numeric specs (canvas size/fps, typography/caption rules, pacing/pause rules, color/lighting profile, audio LUFS/ducking, and rendering pipeline note: FFmpeg/ASS vs Remotion/HyperFrames).
5. **Hard Rule:** Study structure, timing, typography, and color mechanics only — never reuse a reference creator's shots, script, face, name, or branding.
