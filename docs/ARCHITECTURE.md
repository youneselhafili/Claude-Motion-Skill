# Architecture

[Back to README](../README.md) · [Installation](INSTALLATION.md) · [Usage](USAGE.md) · [Examples](EXAMPLES.md)

<div dir="rtl">

**ملخص بالعربية:** المستودع يحتوي على تعليمات المهارة فقط، أما المحرّك والمشاهد فيكتبها Claude داخل كل مشروع فيديو. أساس المعمارية أن كل لقطة تُحسب من رقمها وحده بواسطة <code dir="ltr">renderFrame(f)</code>. يلتقط Playwright اللقطات من Chromium، ثم يرمّزها FFmpeg مع الصوت. الكود في هذا الملف نموذج مصغّر للشرح وليس محرّك المهارة.

</div>

This page describes the system that the skill tells Claude to build. The source of truth is [Claude-motion-skill.md](../Claude-motion-skill.md). None of the project files below ship with this repository.

## Rendering

![Rendering architecture](images/architecture.svg)

```mermaid
sequenceDiagram
    participant R as Render script
    participant P as Playwright and Chromium
    participant C as Composition
    participant F as FFmpeg
    R->>P: Open the page at target size
    loop Every frame f
        R->>P: Call renderFrame(f)
        P->>C: Set every element for f
        P-->>R: Screenshot
    end
    R->>F: Frames and mixed audio
    F-->>R: final.mp4
    R->>F: Inspect the export
```

### The frame contract

`renderFrame(f)` must set the state of every element using only `f`, the timeline, the theme and seeded values.

| Allowed | Forbidden | Reason |
|---|---|---|
| Inline styles computed from `f` | CSS transitions and animations | They follow the browser's clock |
| Seeded `rand(n)` | `Math.random()` | Frames would change between renders |
| `f / fps` | `Date` and timers | Capture speed is not playback speed |

This makes frames independent. One frame can be inspected or rendered again without replaying the video.

The DOM is the default because browser layout handles Arabic shaping and mixed-direction text. Another stack is used only if you name one.

### Minimal render loop

This teaching example shows the contract. It is not the engine that Claude writes, and it leaves out audio, scenes, checks and the theme. Save it as `render.mjs`, run `npm install playwright`, then `node render.mjs`:

```js
import { chromium } from "playwright";
import { mkdirSync } from "node:fs";
import { execFileSync } from "node:child_process";

const fps = 30, frames = 30, width = 1080, height = 1920;
mkdirSync("frames", { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width, height } });
await page.setContent(`
  <body style="margin:0;background:#1b1e29;color:#eceae6">
    <h1 id="title" dir="rtl" style="font:800 96px sans-serif;text-align:center;margin-top:800px">القراءة تبدأ بصفحة</h1>
    <script>
      const clamp = x => Math.min(1, Math.max(0, x));
      const easeOut = x => 1 - (1 - x) ** 3;
      window.renderFrame = f => {
        const p = easeOut(clamp((f + 6) / 18)); // 6 frames of pre-roll: frame 0 is not blank
        title.style.opacity = p;
        title.style.transform = "translateY(" + (1 - p) * 80 + "px)";
      };
    </script>`);
await page.evaluate(() => document.fonts.ready);

for (let f = 0; f < frames; f++) {
  await page.evaluate(n => window.renderFrame(n), f);
  await page.screenshot({ path: `frames/${String(f).padStart(5, "0")}.png` });
}
await browser.close();

execFileSync("ffmpeg", ["-y", "-framerate", String(fps), "-i", "frames/%05d.png",
  "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "demo.mp4"], { stdio: "inherit" });
```

## Engine primitives

`src/engine.js` implements each of these once:

| Primitive | Purpose |
|---|---|
| `ease` | Named easing curves |
| `spring(frame, start, config)` | Physical settling; the default uses damping 14, stiffness 140, mass 0.8 |
| `stagger(items, step)` | Offsets a group of entrances |
| `prog(t, t0, t1, ease)` | Eased progress between two times |
| `rand(n)` | Repeatable variation |
| Layer helper | Assembles the five layers |
| Caption renderer | Boxed keywords, safe zones, right-to-left text |
| Ken Burns and idle motion | Keeps stills, and elements alive for more than 2 seconds, moving |
| Sound recipes | Thud, tick, pop, whoosh, chime and plug |

## Layers

![Layer stack](images/layer-stack.svg)

The order is background, assets, graphics and type, grade, then grain and vignette.

## Data files

### `timeline.json`: when things happen

| Field | Meaning |
|---|---|
| `fps`, `width`, `height`, `duration_s` | Output format |
| `beats[].id`, `start`, `end` | Named sections, in seconds |
| `headline`, `keyword` | Main line and emphasised word |
| `elements[].in`, `out` | Entrance time, and exit time or `"with-beat"` |
| `elements[].enter`, `sfx` | Entrance type and its sound |
| `beats[].sfx[]` | Cue times and types |

Scenes refer to named beats, not hard-coded start times. A complete file is in [Examples](EXAMPLES.md#timeline).

### `theme.json`: how things look

It holds the palette, typefaces, sizes, corner radius and safe zones. Generating CSS variables from it, such as `:root { --accent: … }`, is the approved pattern. Raw colours and easing values should not be scattered through components.

## Audio

```mermaid
flowchart LR
    cue["Cue times"] --> fx["Synthesised effects"] --> mix["FFmpeg mix"]
    bed["Licensed music or<br/>synthesised pad, optional"] --> mix
    vo["Voice, optional, mixed last"] --> mix --> aac["AAC track"]
```

Picture and sound read the same timeline. Voice is never time-stretched, so the picture must follow the voice.

## Checks

| Check | Rule |
|---|---|
| Geometry audit | At least every 3rd frame: clipping, overlap, safe zones, minimum text size |
| Reading holds | At least 1 s, plus 0.25 s per word beyond three; closing line at least 2 s |
| Cues | Every element has an exit, and every entrance has a sound |
| Sync | Sound within 1 frame of its cue |
| Text direction | Arabic, English and numbers inspected on rendered frames |
| First and last frame | Hook visible at frame 0; closing line held at the end |
| Export | Exact duration, size, frame rate and a peak near −1.5 dB |

The final build must report zero geometry issues.

### Safe zones

![Safe zones](images/safe-zones.svg)

For 1080×1920, essential content stays within x 60–1020 and y 90–1650. The skill also says that platform controls cover about 120 px on the right, which begins near x = 960. The two ranges overlap, so keep critical text left of 960 where controls appear.

---

Released under the [MIT License](../LICENSE) | منشور برخصة MIT
