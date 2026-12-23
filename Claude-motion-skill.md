---
name: motion-from-reference
version: 3.0.0
description: Turn any reference animation video into a reusable motion system, then produce new videos in that style with launch-grade craft. Use when the user gives a reference video and wants videos like it, or asks for motion graphics / animated reels / kinetic typography with Claude.
---

# Motion From Reference

One reference video in → its motion system extracted → new videos that look
expensive. Every frame is code. No After Effects, no video generator needed.

**Core principle: there is NO fixed template.** The template is *derived*
from the user's reference video, every time. This skill provides the engine
(primitives, craft rules, checks, render stack) — the reference provides
the identity. If the user loves the derived template, they may save it as
their own reusable template at the end (Stage 7). Never start from a
preset look.

## Default render stack (use unless the user names another)

HTML/CSS/JS composition → headless Chromium (Playwright) screenshots, one
per frame → ffmpeg encode (H.264 CRF 17 + AAC). DOM is the default because
Arabic shaping and bidi text come free; canvas `fillText` handles them
badly. The composition is a pure function of frame number: a global
`renderFrame(f)` sets every element's state for frame `f`; no CSS
transitions, no `Math.random`, no `Date`. SFX are synthesised (Web Audio
recipes rendered offline, or ffmpeg-generated tones/noise) and mixed by
ffmpeg against the cue sheet. Voice, if any, is mixed last and never
time-stretched.

## The loop (never skip a stage, stop at gates)

1. **Scaffold** the project folders + scripts
2. **Analyse the reference** → `STYLE.md` (the derived template spec)
3. **Intake** → brand/format choices → `BRAND.md`
4. **Beat sheet** → `timeline.json` + claim check — **GATE: user approves**
5. **Build** → composition from engine primitives + derived identity
6. **Self-check** → contact sheet + automated frame checks — **GATE**
7. **Render + verify** → MP4; offer to save derived template

**Gate rule:** at each gate, present the evidence and stop for approval.
If the user has opted out of questions (autonomous/test run), log the
gate's evidence in `REPORT.md`, record the default choice you made, and
continue. Never skip the evidence itself.

## Stage 1 — Scaffold

Create exactly this structure first, before any creative work:

```
project/
  reference/   video file, frames/, transcript.txt, STYLE.md
  brand/       BRAND.md, logo/, fonts/
  assets/      icons/, images/, sfx/, manifest.md
  src/         engine.js, index.html, scenes/, timeline.json, theme.json
  scripts/     extract-frames, contact-sheet, check, render
  checks/      contact sheets, check reports
  output/      drafts/, final.mp4
  NOVELTY.md
  REPORT.md
```

Write working versions of the four scripts at scaffold time — not stubs:
- `extract-frames`: ffmpeg scene-cut extraction + 2fps sampling + 10fps
  strips around 3 chosen transitions (see Stage 2).
- `render`: Playwright loop calling `renderFrame(f)` per frame,
  screenshotting at target resolution, then ffmpeg encode + audio mix.
- `check`: DOM-geometry audit (Stage 6) run in the page at sampled frames.
- `contact-sheet`: ffmpeg tile of one still per beat, frame numbers burned in.

## Stage 2 — Analyse the reference → STYLE.md

Extract frames (ffmpeg scene cuts + 2fps). **Blur/whip transitions defeat
cut detection** — if scene detection finds almost nothing, pull 10fps
frame strips around a few transitions and read the motion from those.
Transcribe audio with word timings: Whisper (`faster-whisper` or
`openai-whisper`, word_timestamps on). On Windows set `PYTHONUTF8=1`
before running Whisper or it crashes on console encoding.
Measure, don't guess. Fill every field:

- **Identity:** palette (exact hex, sampled from frames), typography
  (closest matching families + weights + size ratios + case — exact fonts
  cannot be read off a video: name the closest locally installed match,
  record match confidence, only *offer* a download, never fetch silently),
  background treatment, texture/grain, radius, shadows.
- **Layout:** margins, safe zones, caption/avatar/logo positions, grid.
- **Motion language:** entrance/exit patterns, easing feel, stagger rhythm,
  camera behaviour, transition types, idle motion, overshoot amount.
- **Pacing:** beat lengths, reading holds, hook (first 3s), CTA structure,
  voice rate in words/second if narrated.
- **Sound:** SFX type per entrance, music role, silence beats.
- **Signature devices:** 3–5 recognisable moves; mark mandatory vs occasional.
- **Forbidden:** what this style never does.

Capture the *system*, never the content: no copying the reference's creator,
face, handle, wording, exact scenes or signature assets. Same DNA, fresh
compositions. If no reference is given, offer a style menu instead (dark
kinetic / paper collage / minimal Swiss / neon HUD / editorial serif /
flat-vector explainer) and derive STYLE.md from the chosen direction.

## Stage 3 — Intake → BRAND.md

Ask once: user's colours/fonts/logo/avatar (or "use the reference's"),
language incl. RTL/Arabic rules, format (default 1080×1920, 30fps),
voice source (their recording / TTS / none), topic + script.
Their videos must look like *them* — never like the reference creator,
never like any existing template.
**Music default:** if there is no music source, produce SFX-only and say
so in REPORT.md; optionally synthesise a quiet pad from the engine if the
reference's identity depends on a bed. Never use unlicensed music.

## Stage 4 — Beat sheet → timeline.json  [GATE]

- Script first. With voice: word timings; every entrance lands on its cue.
- **Claim check:** verify every technical/factual claim in the script
  against a reliable source before building. Illustrative numbers must
  carry an on-screen "example" marker in the viewer's language
  (e.g. «مثلًا» / "example") so they never pass as real readings.
- **Timing budget (compute before writing beats):**
  `total = hook + Σ(explain beats) + closing hold`.
  Reading holds: ≥1s short phrase, +0.25s/word beyond three words,
  ≥2s final line/CTA. Explain beats get what remains after hook and
  closing are reserved; if a beat's hold falls below its reading minimum,
  cut words or beats — never steal from the closing hold.
  The checker (Stage 6) validates holds automatically; a timeline that
  breaks them fails the gate.
- Named beats per scene; never hardcode start times in components.
- Every element gets an explicit exit: an `out` cue in the timeline, or
  "exits with the beat" (tied to the next beat's transition cue).
- Rhythm: HIT → hold → build → HIT. Movement in the first 15 frames.
  **Frame 0 must already show the hook** (headline/visual readable) —
  frame 0 becomes the thumbnail; pre-roll entrances by ~6 frames so
  nothing starts from a blank background. Never >90 frames without a new
  visual element.
- SFX cue per entrance, stored with the beat.
- Present the beat sheet + rough style frames (palette/type/layout
  mock per beat — real stills come at Stage 6, after the build).
  **Stop for approval.**

### timeline.json schema (minimal, extend as needed)

```json
{
  "fps": 30, "width": 1080, "height": 1920, "duration_s": 10.0,
  "beats": [
    { "id": "hook", "start": 0.0, "end": 3.0,
      "headline": "…", "keyword": "…",
      "elements": [
        { "id": "battery", "in": 0.2, "out": "with-beat",
          "enter": "scale-blur", "sfx": "pop" }
      ],
      "sfx": [ { "t": 0.2, "type": "pop" }, { "t": 2.8, "type": "whip" } ] }
  ]
}
```

### theme.json schema

```json
{
  "palette": { "bg": "#1b1e29", "card": "#303441",
               "text": "#eceae6", "accent": "#ff7500" },
  "type": { "headline": "Alexandria", "headline_weight": 800,
            "body": "Cairo", "headline_px": 96, "min_text_px": 30 },
  "radius_px": 28, "safe": { "x": [60, 1020], "y": [90, 1650] }
}
```

Components read theme.json only. In the DOM workflow, generating CSS
variables from theme.json (`:root { --accent: … }`) is the compliant
pattern — no raw hex or easing values scattered in components.

## Stage 5 — Build (engine + derived identity)

Build from primitives, styled by STYLE.md + theme.json. No preset layout.

**Engine primitives (implement once in src/engine.js):**
- `ease` library, `spring(frame, start, config)`, `stagger(items, step)`,
  `prog(t, t0, t1, ease)`, seeded `rand(n)`.
- Layer stack helper: background → assets → graphics/type → grade →
  grain + vignette.
- Caption renderer: boxed keywords, safe-zone aware, RTL/bidi correct.
- Ken Burns for stills; idle breathing for elements alive >2s.
- SFX synth recipes: thud, tick, pop, whoosh, chime, plug —
  parameterised by weight; cue sheet reads timeline.json. Whooshes read
  ~0.1s late due to fade-in ramp — start them one ramp earlier.

**Craft rules with numbers:**
- Easing by role: entrances `cubic-bezier(0.16,1,0.3,1)`; exits
  `cubic-bezier(0.6,0,0.9,0.35)` at ~half entrance duration; state changes
  `cubic-bezier(0.65,0,0.35,1)`; overshoot `cubic-bezier(0.55,0,0.2,1.12)`
  or springs (settle: damping 14 / stiffness 140 / mass 0.8).
- Linear only for continuous motion (rotation, drift, grain).
- Entrances animate 2–3 properties together; lone fade is forbidden.
- Stagger: words ~0.09s, list items 0.2–0.25s, dots/rings ~0.06s.
  Nothing enters simultaneously.
- Overlap scenes; camera alive (push/pan/punch-in); no static slides.
- **Headline fit:** one line, auto-fit down to the safe width, minimum
  56px at 1080 wide; below that, shorten the copy or split to two lines.
  Never let a headline clip — measured reference sizes often overflow
  with new copy, especially Arabic.
- **Minimum text size:** 30px at 1080 width (scale proportionally for
  other widths). Nothing smaller ships.
- **Safe zones (1080×1920):** keep essential content inside
  x 60–1020, y 90–1650. Platform UI (Reels/TikTok/Shorts captions,
  buttons, progress) owns roughly the bottom 270px and right 120px.
  If the reference places signature elements inside a UI band, keep the
  device but move it inside the safe zone — platform legibility wins.
- **RTL mirroring:** text and layout flow mirror; physical objects and
  LTR UI paths do not (a battery's terminal, a progress fill direction,
  Settings → Battery paths stay physically correct).
- Real logos/screenshots first; never fake UI/results; manifest assets
  in `assets/manifest.md` with source and rights.

**Anti-patterns (the "cheap" look):** everything fading in at once, uniform
durations, linear starts/stops, flat colours, no texture, tiny labels,
empty stage, dead frames, blank frame 0.

## Stage 6 — Self-check  [GATE]

- Contact sheet: one still per beat; inspect every frame.
- Automated DOM-geometry audit at least every 3rd frame: text
  clipping/overflow, element overlaps, safe-zone violations, text below
  minimum size. Zero issues required on the final build.
- Timeline validation: reading holds (incl. ≥2s closing), exit cues
  present for every element, SFX cue per entrance.
- Sync check: SFX onsets within ±1 frame of cues; entrances on spoken cues.
- Bidi check on rendered frames (mixed Arabic/English order, numbers).
- Frame 0 shows the hook; last frame holds the closing line/CTA.
- Report pass/fail per item with fixes in `checks/`. **Stop for approval
  before render** (or log and continue under the gate rule).

## Stage 7 — Render, verify, offer template save

- MP4 H.264 CRF ~17, 1080×1920, 30fps (60 only for heavy fast motion).
- Verify export: duration exact, resolution/fps, first/last frame, text,
  audio levels (peak ≈ −1.5 dB, no clipping), sync.
- Log compositions/metaphors/transitions in NOVELTY.md; next video must
  use a fresh visual form inside the same DNA.
- Write REPORT.md: output specs, verification table, default choices
  made without asking, anything skipped and why.
- Ask: "Save this derived template as your reusable template?" If yes,
  package STYLE.md + theme.json + engine + scenes as `template/` with a
  README. If no, discard — next reference starts fresh.
