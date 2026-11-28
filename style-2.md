# Style — "Kinetic Type Collage" (reel DZWLhE3uEhO)

_Study of one reference reel, measured 2026-11-26. Source kept at
`references/DZWLhE3uEhO.mp4` (study only — never reuse its shots, words, person,
name or branding). This is a SECOND style for this project; it does not replace
`style.md` unless Eric says so._

The reel: a US real-estate agent's talking-head ad, 32.2s. The whole style is
**kinetic typography layered around the speaker** — there are no bottom
subtitles at all. Words become the set design.

## 1. Canvas & format
- 1080×1920 (9:16), ~30 fps. (Our exports stay 2K 1440×2560 per style.md §1 —
  multiply all px sizes below by 1.333.)
- Total 32.2s = ~27.8s of speech + a **4.4s silent end card**.

## 2. The caption system (the heart of this style)
Three tiers, all driven by word timestamps, all **lowercase**:

| Tier | What | Look | Size (1080-wide) | Position |
|---|---|---|---|---|
| **Display word** | the phrase's key nouns/verbs ("buyer", "moved in", "agent", "dollar") | Heavy rounded grotesque (Archivo Black / Anton class), **lemon yellow ≈ #F0DC6E** (sampled core #DFCB64) | ~200–240px, up to ~55% of frame width | Upper third, centred on the speaker |
| **Number callout** | money/stats ("45K", "75") | Same font, **gold gradient ≈ #B89F5F**, "45K" mixes outline + fill | ~240–280px tall | Centre frame, over the torso |
| **Connector stream** | every other spoken word, one at a time | Bold white lowercase | ~55–65px | Chest height, centre |

Rules:
- **Words accumulate.** A display word stays on screen, ghosting back to
  ~40–60% opacity, while the next words pop in around it — each phrase builds a
  small collage, then the slate clears at the sentence break. At any moment you
  can read the whole current phrase, scattered at different scales.
- **Layering:** display words sit *behind* the speaker (she is rotoscoped/masked
  over them) as often as in front — text wraps around her head and shoulders.
- **Animation:** every word pops/scales in on its spoken timestamp with a slight
  overshoot; some slide in with motion blur. Nothing fades gently — entries are
  punchy, exits are the ghost-back or a hard clear.
- No caption box, no outline-heavy subtitle bar, nothing at the bottom of frame.

## 3. Neon icon accents
- Glowing **neon-sign line icons** in the same lemon yellow appear beside her
  for concrete nouns, roughly one every 5–7s: phone + shopping cart ("phone
  sales"), a figure knocking on a door ("door-to-door"), a graduation cap
  ("bachelor's"), a gear ("repair").
- Thin line weight, soft outer glow, placed in the empty space beside her head,
  held ~1–2s. One icon at a time.
- One-off device (~22s): a white camera-focus corner-bracket frame snaps around
  her face for a two-word beat ("Your … the").

## 4. Camera & setups
Two setups, intercut — the movement comes from her, not the edit:
- **Walking setup (hook + close, 0–8s and 24–28s):** she walks toward camera
  through the location, so the shot naturally grows full-body → medium.
- **Seated setup (middle, 8–24s):** static medium shot, seated, hands talking.
- Final line gets a **punch-in close-up** ("…every single dollar", ~26–28s).
- Cuts measured at 2.4 / 7.6 / 8.8 / 17.0 / 23.3 / 24.1 / 28.1s — only ~7 picture
  cuts in 32s. Transitions are **whip/motion-blur smears**, not clean cuts,
  at setup changes. The *text* changing every word supplies the pace.

## 5. Pace & speech
- **190 wpm** — slower than style.md's 210–230. Pauses are kept, not crushed:
  eight gaps of 0.26–0.54s survive, including a 0.54s beat after the hook line.
- First word at **0.0s** — the hook starts on the first frame.
- Script shape (steal the structure, never the words):
  1. **Proof hook with numbers** — a result with two money figures in line one.
  2. **Contrarian jab** — "the other person said X was the only option."
  3. **"One of us was lying"** tension line.
  4. **Credential stack** — three quick proof beats (started at…, did…, degree in…).
  5. **Differentiator** — "I treat every deal like it's my own."
  6. **Closing threat** — "if yours isn't doing this, you're leaving money on the table."

## 6. Colour & grade
- Dark **teal-green** location grade: deep green-teal shadows, warm skin,
  bright window highlights. High contrast, premium real-estate look.
- Her outfit (pale yellow) **matches the text palette** — wardrobe and graphics
  are one colour story: lemon yellow + gold on dark teal.
- End card: her portrait blown up and heavily blurred as the background, a small
  sharp portrait card centred, name + job title in small white text beneath.
  Held 4.4s, no voice.

## 7. Audio
- Mix measured **−14.3 LUFS integrated, peak −0.7 dBFS**, loudness range 6.4 LU.
- Voice is dry and forward; any music bed is buried under it (not separable in
  the mix). Match: master to ≈ −14 LUFS, peak ≤ −1.0 dBTP.

## 8. Building this style (our pipeline)
- This needs **Remotion or HyperFrames**, not ASS subtitles: per-word layers,
  ghost-back opacity, behind-subject masking and icon animation are layer work.
- Prep per video: word timestamps (faster-whisper), pick each phrase's 1–2
  display words + any number callout, cut a subject mask for the behind-text
  beats, draw/source neon icons for the concrete nouns in the script.
- Effort note: this is several times slower to build than the style.md caption
  system. Best reserved for hero/offer videos, not daily posts.

## 9. Hard rules
- Study only: never reuse this creator's shots, phrases, script, name, face,
  icons or end-card details.
- If Eric adopts any element into style.md (e.g. number callouts, ghost-back
  accumulation), record it there as an amendment — this file stays a study.
