# Examples

[Back to README](../README.md) · [Installation](INSTALLATION.md) · [Usage](USAGE.md) · [Architecture](ARCHITECTURE.md)

<div dir="rtl">

**ملخص بالعربية:** كل ما في هذه الصفحة أمثلة توضيحية للتخطيط، وليست نتائج أنتجتها المهارة. المثال الأول ريلز عربي مدته 10 ثوانٍ مع ملف التوقيت كاملًا، وبعده نماذج طلبات يمكنك تعديلها.

</div>

> [!IMPORTANT]
> Everything here is illustrative. The repository does not yet include a video rendered by the skill. A real demo will be labelled as one when it is added.

## Example 1: a 10-second Arabic reel

![Illustrative storyboard with four beats](images/example-beats.svg)

**Brief**

```text
/motion-from-reference
Reference: ./reference.mp4
Make a 10-second Arabic reel about starting a daily reading habit.
1080×1920, 30 fps, sound effects only, no factual statistics.
```

**Beat sheet**

| Beat | Time | Line | English meaning | Picture |
|---|---|---|---|---|
| `hook` | 0.0–3.0 s | القراءة تبدأ بصفحة | Reading starts with one page | A page, then an underline |
| `explain-1` | 3.0–5.2 s | صفحة واحدة كل يوم | One page every day | A second page lands |
| `explain-2` | 5.2–7.4 s | ثم صفحة بعدها | Then the page after it | The stack grows |
| `closing` | 7.4–10.0 s | ابدأ الليلة | Start tonight | An open book |

**Timing budget**

```text
total = hook + explain beats + closing hold
10.0  = 3.0  + (2.2 + 2.2)   + 2.6
```

`explain-1` has four words, so it needs at least 1.25 seconds of reading time. The closing needs at least 2 seconds; its 2.6-second beat leaves up to 0.6 seconds for the entrance.

<a id="timeline"></a>

**`timeline.json`**

```json
{
  "fps": 30, "width": 1080, "height": 1920, "duration_s": 10.0,
  "beats": [
    { "id": "hook", "start": 0.0, "end": 3.0,
      "headline": "القراءة تبدأ بصفحة", "keyword": "بصفحة",
      "elements": [
        { "id": "hook-line", "in": -0.2, "out": "with-beat", "enter": "rise-blur", "sfx": "thud" },
        { "id": "page", "in": 0.4, "out": "with-beat", "enter": "scale-blur", "sfx": "pop" },
        { "id": "underline", "in": 1.6, "out": "with-beat", "enter": "draw-scale", "sfx": "tick" }
      ],
      "sfx": [ { "t": 0.0, "type": "thud" }, { "t": 0.4, "type": "pop" },
               { "t": 1.6, "type": "tick" }, { "t": 2.8, "type": "whoosh" } ] },
    { "id": "explain-1", "start": 3.0, "end": 5.2,
      "headline": "صفحة واحدة كل يوم", "keyword": "كل يوم",
      "elements": [
        { "id": "daily-line", "in": 3.0, "out": "with-beat", "enter": "rise-blur", "sfx": "tick" },
        { "id": "page-2", "in": 3.4, "out": "with-beat", "enter": "slide-rotate", "sfx": "pop" }
      ],
      "sfx": [ { "t": 3.0, "type": "tick" }, { "t": 3.4, "type": "pop" } ] },
    { "id": "explain-2", "start": 5.2, "end": 7.4,
      "headline": "ثم صفحة بعدها", "keyword": "بعدها",
      "elements": [
        { "id": "next-line", "in": 5.2, "out": "with-beat", "enter": "rise-blur", "sfx": "tick" },
        { "id": "stack", "in": 5.6, "out": "with-beat", "enter": "slide-rotate", "sfx": "pop" }
      ],
      "sfx": [ { "t": 5.2, "type": "tick" }, { "t": 5.6, "type": "pop" }, { "t": 7.2, "type": "whoosh" } ] },
    { "id": "closing", "start": 7.4, "end": 10.0,
      "headline": "ابدأ الليلة", "keyword": "الليلة",
      "elements": [
        { "id": "cta", "in": 7.4, "out": "with-beat", "enter": "scale-blur", "sfx": "chime" },
        { "id": "book", "in": 7.6, "out": "with-beat", "enter": "scale-rotate", "sfx": "thud" }
      ],
      "sfx": [ { "t": 7.4, "type": "chime" }, { "t": 7.6, "type": "thud" } ] }
  ]
}
```

`hook-line` starts at −0.2 s, which is 6 frames before the video begins, so frame 0 already shows the line. Its sound plays at 0.0 because nothing can sound earlier. Entrance names such as `rise-blur` are examples; Claude defines them from your reference.

## Example 2: a narrated explainer

```text
/motion-from-reference
Reference: ./reference.mp4
Voice: ./voice.wav, English. Do not change its speed.
Get word timings and land each entrance on its spoken cue.
Brand: use ./logo.svg, colour #0f766e, font Inter.
Check every factual claim and show me the sources at the beat sheet.
```

The recording sets the timing here. Whisper is needed.

## Example 3: no reference

```text
/motion-from-reference
I have no reference video. Show me the style menu.
I need a 20-second product tip in Arabic and English.
```

Claude offers the six style directions and derives `STYLE.md` from your choice.

## Example 4: reuse a saved template

```text
Use the saved template in ./template for a new 12-second video.
Topic: three ways to name files. Read NOVELTY.md and choose a visual form
we have not used.
```

## Contribute a real demo

Include the final video, the prompt, `timeline.json`, `theme.json` and `REPORT.md`, and confirm that you may publish every asset. See [CONTRIBUTING.md](../CONTRIBUTING.md).

---

Released under the [MIT License](../LICENSE) | منشور برخصة MIT
