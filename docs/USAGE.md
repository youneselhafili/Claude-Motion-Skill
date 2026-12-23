# Usage guide

[Back to README](../README.md) · [Installation](INSTALLATION.md) · [Architecture](ARCHITECTURE.md) · [Examples](EXAMPLES.md)

<div dir="rtl">

**ملخص بالعربية:** جهّز الفيديو المرجعي وهويتك ونصّك، ثم استدعِ <code dir="ltr">/motion-from-reference</code>. سيتوقف Claude مرتين لطلب موافقتك: بعد مخطط المشاهد، وبعد لوحة اللقطات وتقرير الفحص. لا توافق في المرة الأولى قبل مراجعة الصياغة والتوقيت والمعلومات، ولا في الثانية قبل التأكد من سلامة النص العربي وخلو التقرير من المشكلات.

</div>

## Prepare

| Item | Notes |
|---|---|
| Reference video | A local file with clear motion and sound. Use it for analysis only unless you hold the rights |
| Brand | Colours, fonts, logo and avatar, or "use the reference's" colours and fonts |
| Script | A draft or a topic |
| Format | Default: 1080×1920 at 30 fps |
| Voice | Your recording, text-to-speech or none |
| Music | Only with a source you may use |

No reference? Say so, and Claude will offer a menu of style directions.

## Start

Open Claude Code in a new folder that contains the reference, then write:

```text
/motion-from-reference
Reference: ./reference.mp4
Goal: a 15-second Arabic explainer for Instagram Reels
Format: 1080×1920, 30 fps
Brand: navy #14213d, amber #fca311, font Cairo, logo in ./logo.svg
Voice: none. Sound effects only.
Script: propose one about how to plan a week in ten minutes.
```

The same request in Arabic:

<div dir="rtl">

> استخدم مهارة motion-from-reference. المرجع هو reference.mp4. أريد فيديو عربيًا مدته 15 ثانية بمقاس 1080×1920 يشرح كيف تخطط لأسبوعك في عشر دقائق. الألوان كحلي وكهرماني، والخط Cairo، بمؤثرات صوتية فقط ودون تعليق.

</div>

## What happens, and what you do

| Stage | Claude | You |
|---|---|---|
| 1. Scaffold | Creates folders and scripts | Nothing |
| 2. Analyse | Writes `reference/STYLE.md` | Say if a finding looks wrong |
| 3. Intake | Asks once, writes `brand/BRAND.md` | Answer |
| 4. Beat sheet | Presents the script, timing and rough style frames | **Approve or revise** |
| 5. Build | Writes the engine and scenes | Nothing |
| 6. Self-check | Presents the contact sheet and check report | **Approve or revise** |
| 7. Render | Exports and verifies the MP4 | Watch it, then decide on the template |

### Gate 1: review the beat sheet

- [ ] The first three seconds give a reason to keep watching.
- [ ] Every line can be read aloud comfortably before it leaves.
- [ ] The final line stays for at least 2 seconds.
- [ ] Claims have been checked, and example numbers are marked as examples.
- [ ] Every element has an entrance, an exit and a sound cue.

These frames are rough mock-ups. Real stills come at the next gate. Useful replies:

```text
Approved.
```

```text
Not approved. Shorten beat 2 to four words and give the closing line 2.5 seconds.
```

### Gate 2: review the stills

- [ ] The audit reports zero issues.
- [ ] Frame 0 already shows the hook.
- [ ] Arabic letters join correctly, and numbers and English words sit in the right place.
- [ ] Nothing essential sits under the platform's buttons.
- [ ] The last frame holds the closing line.

### Verify the final MP4

Claude records its verification in `REPORT.md`. To check it yourself:

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of default=noprint_wrappers=1 output/final.mp4
ffmpeg -hide_banner -i output/final.mp4 -af volumedetect -vn -f null -
ffmpeg -y -i output/final.mp4 -frames:v 1 checks/first-frame.png
```

Expect `h264` and `aac`, your chosen size, `30/1`, the planned duration and a `max_volume` near −1.5 dB. Finally, watch the whole video on a phone with sound.

## Work without interruptions

```text
Run without asking questions. Log both gates and every default choice in REPORT.md.
```

Read `REPORT.md` before publishing, because nobody approved the choices along the way.

## Make the next video

If you saved the template, point Claude to the `template/` folder. `NOVELTY.md` lists the visual forms already used, and the next video should use a fresh one within the same style. If you did not save it, the next reference starts from nothing.

## If something goes wrong

See [Troubleshooting](../README.md#troubleshooting).

---

Released under the [MIT License](../LICENSE) | منشور برخصة MIT
