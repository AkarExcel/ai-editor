# Video Editing Style Guide

> **Format**: Talking to Camera / Voiceover Reels & Shorts  
> **Target Ratio**: 9:16 Vertical (`1080 x 1920` @ 30/60 fps)  
> **Source Analysis**: Synthesized from frame-by-frame and acoustic metrics of 3 reference reels (`Dd99MeNtlIm`, `DfXw7sSoYPu`, `Dey3OVUkWzO`).

---

## 1. Pacing & Delivery
* **Target Speech Cadence**: `175 - 195 WPM` (2.9 - 3.25 words/sec).
  * *Hook (0–3s)*: `200 - 210 WPM` (3.5 words/sec) — immediate momentum.
  * *Core Body*: `175 - 185 WPM` — clear articulation with continuous flow.
  * *CTA / Takeaway*: `190 WPM` — punchy closing statement.
* **Pause Removal (Breath Cutting)**:
  * Cut all non-speech pauses and breaths longer than **`120ms` (0.12s)**.
  * Pre-speech lead-in padding: **`40ms`** (avoids clipping first plosive/consonant).
  * Post-speech trailing padding: **`60ms`** (prevents abrupt vowel cut-offs).
  * Intersentence gap target: **`180ms - 220ms`** (tight, zero dead air).

---

## 2. Shot Length & Camera Framing
* **Visual Reset Frequency**: Cut or reframe every **`2.2 - 3.0s`** (hard limit: `3.5s` maximum on any static shot).
* **Shot Composition Mix**:
  * `55%` Neutral A-Roll: Medium closeup (`1.0x` zoom, chest-up framing, eye-line at `y = 35%` from top).
  * `30%` Punch-In Resets: Digital push zoom (`1.18x - 1.22x` scale, anchor centered on speaker's eyes).
  * `15%` B-Roll / Overlays: Screen recordings, diagrams, UI demonstrations, or full-bleed context slates.
* **Punch-In Rule**: Jump cut from `1.0x` to `1.20x` on key thesis statements, counter-intuitive claims, or punchlines. Jump back to `1.0x` on the next logical point.

---

## 3. Subtitles & Typography
Subtitles are generated via `faster-whisper` word-level timestamps and burned or rendered with exact geometric bounds.

* **Screen Placement**:
  * **Vertical Position**: `y = 56%` from top (`marginV = 520px` from bottom on a `1080x1920` canvas).
  * **Horizontal Position**: Exactly centered (`Alignment: 2` in SubStation Alpha).
  * **Safe Margins**: Minimum `380px` clear from bottom (avoids platform username, caption box, and audio tags); minimum `240px` clear from top.
* **Chunking**:
  * **2 to 4 words per frame** (never exceed 5 words). Single line only.
  * Word duration on screen: `300ms - 650ms` per chunk.
* **Font & Styling**:
  * **Typeface**: `Montserrat ExtraBold` / `The Bold Font` / `Inter Black` (weight `800 - 900`, `UPPERCASE`).
  * **Font Size**: `68px` (1080x1920 canvas) / `45px` (720x1280 canvas).
  * **Base Text Color**: Pure White (`#FFFFFF`).
  * **Active Keyword Highlight**: Vibrant Gold/Yellow (`#FFDE00`) or Electric Cyan (`#00F0FF`).
  * **Stroke / Border**: Pure Black (`#000000`), border width `6.0px` (`BorderStyle: 1`, `Outline: 6`).
  * **Drop Shadow**: Black (`#000000`) with 50% alpha, shadow offset `4px` (`Shadow: 4`).
* **Word Animation**:
  * Active spoken word pops with a subtle scale: `1.0x -> 1.10x` over `80ms` with ease-out, while inactive words remain white at `1.0x`.

---

## 4. Color Grading & Lighting
* **Target Luminance**:
  * Subject Skin Tone: **`115 - 130`** (middle-gray exposure at ~45-50 IRE; clean, healthy skin tones).
  * Background Luminance: **`35 - 65`** (creates separation and natural subject pop without harsh green/blue spill).
* **Color Grade Profile**:
  * **Contrast**: S-curve boost `+12%` (deep true blacks at `0-5 IRE` without crushing shadow detail).
  * **Saturation**: Global `+6%`, skin-tone tones held at `+0%` (natural organic look).
  * **Color Temperature**: Neutral-warm (`5500K - 5700K`).
  * **Vignette**: Radial feather `14%` opacity, outer radius `0.85` (subtly draws viewer gaze toward subject's face).

---

## 5. Graphics, B-Roll & Visual Accents
* **Context Banner / Pill Badge (Top Hook)**:
  * Placed at `y = 18% - 22%` from top.
  * Pill container: Background `#0E0E0ECC` (80% opacity dark slate), corner radius `24px`, inner padding `14px 28px`.
  * Text: `34px - 38px`, Medium Bold, White (`#F0F0F0`).
* **B-Roll & Mockup Framing**:
  * Screen recordings / slides enclosed in modern rounded cards (`border-radius: 20px`, drop shadow `0 20px 40px rgba(0,0,0,0.4)`).
  * Gentle push-in motion on static B-roll: `1.0x -> 1.05x` over `2.5 seconds`.
* **Motion Graphics Easing**:
  * Snappy cubic ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`), animation duration `160ms - 220ms`. Never use linear floats.

---

## 6. Transitions & Cut Mechanics
* **Primary Cut**: Syllable-matched hard jump cut (cut on the onset of the spoken plosive/vowel).
* **Punch Zooms**: Instant frame switch (`1.0x -> 1.20x`) on phrase transitions.
* **Directional Whip / Slide**:
  * Duration: `120ms` (3–4 frames at 30 fps).
  * Use strictly on chapter/topic shifts (max 1–2 times per 60-second video).
  * Accompanied by a low-frequency whoosh SFX (`-18 dBFS`).

---

## 7. Music & Sound Design
* **Master Audio Standards**:
  * Integrated Loudness: **`-14.0 LUFS (±0.5 LUFS)`**.
  * True Peak: **`-1.0 dBFS`** (prevents clipping during Instagram AAC compression).
  * Loudness Range (LRA): **`3.0 - 5.0 LU`** (tightly controlled broadcast compression).
* **Dialogue EQ & Dynamics**:
  * High-Pass Filter: Cut sub-bass rumble below `80 Hz` (`18 dB/oct`).
  * Vocal Presence: Gentle `+2.5 dB` bell boost at `3.2 kHz - 4.5 kHz`.
  * Compressor: Ratio `3.5:1`, Attack `12ms`, Release `80ms`, threshold set for `3 - 5 dB` gain reduction.
* **Background Music**:
  * Tempo: `105 - 122 BPM` (rhythmic drive, low-tempo hip hop or minimalist synth groove).
  * Music Level During Speech: **`-24 dBFS to -26 dBFS`** below speech level.
  * Music Swell (Hook & Punch pauses): Swell up by `+8 dB` to **`-16 dBFS`** over `160ms`.
  * Ducking Sidechain: Voice sidechain triggers ducking with `15ms` attack and `220ms` release.
* **Sound Effects (SFX)**:
  * Text pop / keyword ping: `-18 dBFS` (subtle high-tick/click).
  * Punch zoom / visual reset: `-16 dBFS` (subtle air whoosh / sub drop).

---

## 8. The First 3 Seconds (Hook Blueprint)
* **Lead-in Delay**: **`0.00s`** (first syllable spoken on frame 0; zero silent preroll).
* **Word Density (0–3s)**: **`10 to 14 words`** delivered within the first 3 seconds.
* **Visual Action Sequence**:
  * `0.0s`: Speaker in immediate motion (gesture, eye contact) + Top Topic Pill badge visible.
  * `1.0s - 1.2s`: First visual cut (Punch-in `1.20x` or keyword emphasis pop).
  * `2.2s - 2.5s`: Second visual reset or high-contrast keyword flash.
* **Hook Script Structure**:
  * *Formula*: `[High-stakes outcome or contrarian statement]` + `[The immediate blocker]` + `[Here is the fix]`.

---

## Summary Reference Table

| Dimension | Target Value | Verification Metric |
| :--- | :--- | :--- |
| **Speaking Rate** | `175 - 195 WPM` | `faster-whisper` WPM calculation |
| **Max Pause Length** | `< 120ms` | `ffmpeg silencedetect` |
| **Cut / Zoom Frequency** | Every `2.2 - 3.0s` | `ffmpeg scene` / transform keyframes |
| **Subtitle Position** | `y = 56%` (Center screen, `MarginV: 520px`) | SubStation Alpha header / CSS absolute |
| **Subtitle Chunk Size** | `2 - 4 words` | Single line, `UPPERCASE` |
| **Subtitle Highlight Color** | `#FFDE00` (Gold) or `#00F0FF` (Cyan) | Contrast ratio > 7:1 against dark stroke |
| **Dialogue Loudness** | `-14.0 LUFS` (`Peak: -1.0 dBFS`) | EBU R128 meter |
| **Music Ducking Level** | `-24 dB` to `-26 dB` below dialogue | Sidechain compressor |
| **First 3s Word Count** | `10 - 14 words` (0ms delay) | First audio waveform onset |
