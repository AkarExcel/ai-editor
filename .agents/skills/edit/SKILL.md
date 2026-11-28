---
name: edit
description: >-
  Edit a talking-to-camera or voiceover recording from raw/ into a 1080x1920
  reel in done/ using any swappable style guide (style.md, style-2.md, or a
  user-specified style file). Use whenever the user asks to edit a raw video
  or recording, swap editing styles, or iterate on draft-v1/draft-v2/draft-v3.
---

# Edit Reel (Style-Swappable Pipeline)

Edit a recording in `raw/` into a finished vertical reel in `done/`, adapting pacing, subtitles, color grading, graphics, and audio mastering to whichever style guide the user specifies.

## Style Selection (Swappable)

1. Check which style file the user requested (e.g., `style.md`, `style-2.md`, `style-3.md`, or a custom path). If none was named, list the available `style*.md` files in the workspace root and confirm (default: [style.md](../../../style.md)).
2. Read the selected style file completely before making cut, subtitle, grade, or layout decisions.
3. Choose the rendering stack required by that style:
   - **ASS-subtitle + FFmpeg styles** (e.g., [style.md](../../../style.md)): Use FFmpeg (`libass`) + Python (`.venv\Scripts\python.exe`). You can base cuts/filters on [edit.py](../../../edit.py), extending it for bad-take removal, audio-level cut verification, music mixing, and improved color grading.
   - **Kinetic / multi-layer / masked styles** (e.g., [style-2.md](../../../style-2.md)): Use **Remotion** (`remotion-*` skills) or **HyperFrames** (`hyperframes`, `hyperframes-cli`, `media-use` skills) for per-word layers, ghost-back accumulation, number callouts, behind-subject masking, and icon/card overlays, combined with FFmpeg for audio-verified rough cuts, color grading, and final mastering.

---

## Step 1: Discover Input & Transcribe (Doubtful-Word Gate)

1. Inspect `raw/` (including subdirectories such as `raw/videos/` and `raw/Sound/`) to locate the recording(s). If multiple candidate files exist and the user didn't name one, ask which file to use.
2. Probe the input with `ffprobe` for resolution, fps, duration, pixel format, and audio channels/sample rate.
3. Run `faster-whisper` via `.venv\Scripts\python.exe` with `word_timestamps=True` (prefer `small` or `medium` on CPU `int8` for higher accuracy, or `base` if speed is needed) and save the timestamped word JSON in a working directory (e.g., `raw/temp_processing/`).
4. **Ask about doubtful words before rendering/burning subtitles:**
   - Flag any words with low probability (`< 0.75`), proper nouns, brand/product names, technical terms, numbers, or awkward homophones.
   - Show the user each flagged word with its timestamp and surrounding phrase, and wait for their confirmation/corrections before generating final subtitles.

---

## Step 2: Cut Pauses, Slips & Bad Takes (Audio-Level Verified)

1. Read the full word transcript to detect slips, restarts, filler false starts, and repeated takes.
   - **Always keep the last good take** when a phrase or sentence is repeated.
2. Check every proposed cut timestamp against the **actual audio level** before cutting:
   - Measure silence and energy transitions with `ffmpeg -af silencedetect` and/or Python (`av` + `numpy` short-window RMS envelope).
   - **Preserve word endings, plosives, trailing vowels, and natural breaths** (apply pre/post padding in low-energy valleys, never slicing mid-phoneme).
   - **Keep pauses that serve the meaning** (hook-to-body beats, dramatic pauses, punchline setups) in line with the active style guide (e.g., `style-2.md` keeps `0.26–0.54s` meaning beats; `style.md` tightens dead air `> 120ms` while keeping `180–220ms` intersentence rhythm).
3. **Never speed up the speaker's voice:** Keep dialogue speed strictly at `1.0x` (no `atempo` or `setpts` speedup on speech).
4. Verify the rough-cut audio continuity (no clicks/pops at edits; add tiny `5–15ms` audio crossfades if needed).

---

## Step 3: Word-by-Word Subtitles in the Active Style

Render word-by-word subtitles strictly from the user-confirmed transcript and the active style guide:
- **If using `style.md`**: ASS (`libass`), `y = 56%` (`MarginV` scaled to height), centered (`Alignment: 2`), `2–4` words per single-line chunk, `UPPERCASE`, white `#FFFFFF`, active word highlighted in Gold `#FFDE00` (with subtle scale pop), `6px` black outline, `4px` 50% shadow.
- **If using `style-2.md`**: Remotion or HyperFrames kinetic collage — lowercase 3-tier system (display words `#F0DC6E` in upper third, number callouts `#B89F5F` centered over torso, bold white connector stream at chest height), ghost-back word accumulation per phrase clearing at sentence breaks, behind-subject masking where appropriate, and zero bottom subtitle bars.
- **If using another style file**: Follow that file's exact typography, placement, chunking, casing, colors, and animation rules.

---

## Step 4: Background Music (`references/music.mp3`)

1. Check if `references/music.mp3` exists.
2. If it exists, trim or loop it cleanly to match the edited duration, fade in/out cleanly, and mix it **quietly under the voice** per the active style's audio target (typically `-24 dBFS` to `-26 dBFS` below speech, or sidechain-ducked under dialogue).
3. If `references/music.mp3` does not exist, proceed with dry mastered dialogue and note its absence in `edit-notes.md`.
4. Master the final audio mix (80 Hz high-pass, subtle 3.2–4.5 kHz vocal presence, gentle compression, EBU R128 loudness `-14.0 LUFS`, True Peak `<= -1.0 dBFS`).

---

## Step 5: Graphics Only Where They Help

- Add visual elements (hook pill badges, screen/UI B-roll cards, neon-line icons, number callouts, focus brackets, or end cards) **only when they clarify or reinforce a spoken point** and match the active style guide.
- Leave clean talking-head frames untouched when graphics would distract from delivery.

---

## Step 6: Improve Color Grading

1. Extract representative raw frames (hook, middle, close) and inspect exposure, skin tones, white balance, and shadow/highlight headroom.
2. Build an improved color grade matching the active style guide:
   - e.g., `style.md`: neutral-warm (`5500K–5700K`), healthy skin luminance (`115–130`), `+12%` S-curve contrast, `+6%` global saturation without oversaturating skin, subtle `14%` radial vignette.
   - e.g., `style-2.md`: deep teal-green shadows, warm natural skin tones, crisp bright highlights, high contrast.
3. Inspect graded sample frames visually before full export to confirm skin tones remain natural and neither shadows nor highlights clip.

---

## Step 7: Export, Self-Verify & Iterate

1. Export **`1080x1920`** (9:16 vertical, unless the active style explicitly requests another resolution) to **`done/draft-v1.mp4`**.
2. Write **`done/edit-notes.md`** recording:
   - Input filename and active style file
   - Confirmed doubtful-word fixes
   - Cut list (timestamps kept/removed, takes dropped, meaning pauses preserved)
   - Color grade adjustments and measured audio loudness (`LUFS`, `LRA`, `True Peak`)
   - Music and graphics choices
3. **Self-check the exported file before showing the user:**
   - Run `ffprobe` to verify `1080x1920`, fps, codec, and matching video/audio duration.
   - Run `ffmpeg -i done/draft-v1.mp4 -filter_complex ebur128=peak=true -f null -` to verify `-14.0 LUFS` (±0.5) and `TP <= -1.0 dBFS`.
   - Extract and inspect frames across the hook, cut boundaries, active subtitles, graphics, and end card to catch sync drift, clipped words, overlapping text, or grading issues.
4. Present `done/draft-v1.mp4` and `done/edit-notes.md` to the user.
5. **Plain-language revision loop:** Apply requested changes and export sequentially as `done/draft-v2.mp4`, `done/draft-v3.mp4`, etc. (preserving earlier drafts), and append each revision's changes to `done/edit-notes.md`.
