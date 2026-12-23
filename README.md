<a id="top"></a>

<p align="center">
  <img src="docs/images/banner.svg" alt="Claude Motion Skill banner" width="100%">
</p>

<p align="center">
  <strong>Turn one reference video into a reusable motion system, then make new videos in that style.</strong>
</p>

<p align="center" dir="rtl">
  <strong>حوّل فيديو مرجعيًا واحدًا إلى نظام حركة قابل لإعادة الاستخدام، ثم اصنع به فيديوهات جديدة بالأسلوب نفسه.</strong>
</p>

<p align="center">
  <a href="https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip"><img src="docs/images/download-for-claude.svg" alt="Download for Claude" width="280"></a>
</p>

<p align="center">
  <a href="Claude-motion-skill.md">Read the skill</a> ·
  <a href="docs/INSTALLATION.md">Install</a> ·
  <a href="docs/USAGE.md">How to Use</a> ·
  <a href="docs/CLAUDE-AND-CODEX.md">Claude and Codex</a> ·
  <a href="docs/ARCHITECTURE.md">Architecture</a> ·
  <a href="docs/EXAMPLES.md">Examples</a> ·
  <a href="CONTRIBUTING.md">Contribute</a> ·
  <a href="LICENSE">MIT License</a>
</p>

<p align="center" dir="rtl">
  <a href="https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip"><img src="docs/images/download-for-claude-ar.svg" alt="تنزيل المهارة لـ Claude" width="280"></a>
</p>

<p align="center" dir="rtl">
  <a href="Claude-motion-skill.md">اقرأ المهارة</a> ·
  <a href="docs/INSTALLATION.md">التثبيت</a> ·
  <a href="docs/USAGE.md">طريقة الاستخدام</a> ·
  <a href="docs/CLAUDE-AND-CODEX.md">Claude وCodex</a> ·
  <a href="docs/ARCHITECTURE.md">المعمارية</a> ·
  <a href="docs/EXAMPLES.md">الأمثلة</a> ·
  <a href="CONTRIBUTING.md">المساهمة</a> ·
  <a href="LICENSE">رخصة MIT</a>
</p>

## Contents | المحتويات

| # | Section | القسم |
|---:|---|---:|
| 1 | [Project Title and Branding](#branding) | [اسم المشروع وهويته](#branding) |
| 2 | [Project Overview](#overview) | [نظرة عامة](#overview) |
| 3 | [What Is Claude Motion Skill?](#what-is-it) | [ما هي المهارة؟](#what-is-it) |
| 4 | [Key Features](#features) | [أهم المزايا](#features) |
| 5 | [Why Use This Skill?](#why) | [لماذا تستخدمها؟](#why) |
| 6 | [How It Works](#how-it-works) | [كيف تعمل؟](#how-it-works) |
| 7 | [Complete Workflow (Stages 1–7)](#workflow) | [سير العمل الكامل](#workflow) |
| 8 | [Architecture and Rendering Pipeline](#architecture) | [المعمارية ومسار التصيير](#architecture) |
| 9 | [Installation and Setup](#installation) | [التثبيت والإعداد](#installation) |
| 10 | [Requirements and Dependencies](#requirements) | [المتطلبات والاعتماديات](#requirements) |
| 11 | [How to Use with Claude](#usage) | [طريقة الاستخدام](#usage) |
| 12 | [Reference Video Analysis](#reference-analysis) | [تحليل الفيديو المرجعي](#reference-analysis) |
| 13 | [Arabic Typography and RTL Support](#arabic-rtl) | [الخط العربي واتجاه الكتابة](#arabic-rtl) |
| 14 | [Animation and Motion Design Principles](#motion-principles) | [مبادئ التحريك](#motion-principles) |
| 15 | [Audio and Sound Effects](#audio) | [الصوت والمؤثرات](#audio) |
| 16 | [Video Rendering and Export](#rendering) | [التصيير والتصدير](#rendering) |
| 17 | [Examples and Demonstrations](#examples) | [الأمثلة والعروض](#examples) |
| 18 | [Project Structure](#structure) | [هيكل المشروع](#structure) |
| 19 | [Configuration and Customization](#configuration) | [الإعداد والتخصيص](#configuration) |
| 20 | [Troubleshooting](#troubleshooting) | [حل المشكلات](#troubleshooting) |
| 21 | [Frequently Asked Questions (FAQ)](#faq) | [الأسئلة الشائعة](#faq) |
| 22 | [Limitations and Important Notes](#limitations) | [القيود والملاحظات](#limitations) |
| 23 | [Roadmap](#roadmap) | [خارطة الطريق](#roadmap) |
| 24 | [Contributing](#contributing) | [المساهمة](#contributing) |
| 25 | [License](#license) | [الترخيص](#license) |
| 26 | [Author and Credits](#credits) | [المؤلف والشكر](#credits) |

---

<a id="branding"></a>

## 1. Project Title and Branding | اسم المشروع وهويته

**Claude Motion Skill** is the project name. The names you will meet are:

| Item | Value |
|---|---|
| Project | Claude Motion Skill |
| Repository | `youneselhafili/Claude-Motion-Skill` |
| Skill file | `Claude-motion-skill.md` |
| Skill identifier | `motion-from-reference` |
| Skill version | `3.0.0` |

The identifier comes from the skill's own metadata. Claude uses it to recognise the skill, so install the skill in a folder called `motion-from-reference`.

This is an independent community project. It is not made or endorsed by Anthropic.

<div dir="rtl">

**Claude Motion Skill – مهارة صناعة الفيديو والموشن باستخدام Claude** هو الاسم الرسمي للمشروع. أما `motion-from-reference` فهو المعرّف الداخلي المكتوب في بيانات المهارة نفسها، وبه يتعرّف Claude عليها. لذلك يجب أن يحمل مجلد التثبيت هذا الاسم. الإصدار الحالي للمهارة هو `3.0.0`.

هذا مشروع مجتمعي مستقل، وليس من إنتاج شركة Anthropic ولا معتمدًا منها.

</div>

<a id="overview"></a>

## 2. Project Overview | نظرة عامة على المشروع

You give Claude a video whose motion you like. Claude measures how that video moves, looks, sounds and paces itself, and writes the findings down as a style specification. It then uses that specification to build a new video with your brand, your script and your language.

The output is an ordinary MP4. Every frame is drawn by HTML, CSS and JavaScript, captured by a headless browser and encoded by FFmpeg. After Effects and AI video generators are not needed.

![Project workflow: you supply the reference, brand and approvals, Claude writes the specifications, builds, checks and renders](docs/images/workflow.svg)

<div dir="rtl">

تعطي Claude فيديو تعجبك حركته، فيقيس طريقة تحرّكه وشكله وصوته وإيقاعه، ويسجّل النتائج في ملف مواصفات للأسلوب. بعد ذلك يبني من هذه المواصفات فيديو جديدًا بهويتك أنت ونصّك ولغتك.

الناتج ملف MP4 عادي. تُرسم كل لقطة بواسطة HTML وCSS وJavaScript، ثم يلتقطها متصفح يعمل في الخلفية، ويجمعها FFmpeg في فيديو واحد. لا تحتاج إلى After Effects ولا إلى أي مولّد فيديو بالذكاء الاصطناعي.

</div>

<a id="what-is-it"></a>

## 3. What Is Claude Motion Skill? | ما هي هذه المهارة؟

A Claude skill is a Markdown file of instructions that Claude loads when a task calls for it. This one teaches Claude a production method for motion graphics: what to measure, what to build, which numbers to respect, and when to stop and ask you.

It is **not** an application, a library or a template pack. The repository contains no ready-made engine. Claude writes the engine, scenes and scripts for each project by following the skill.

The central rule is that there is **no fixed template**. The look is derived from your reference every time. The skill supplies the engine rules and the craft; the reference supplies the identity.

<div dir="rtl">

المهارة في Claude ملف تعليمات بصيغة Markdown يحمّله Claude عندما تحتاج المهمة إليه. تعلّم هذه المهارة Claude منهجًا لإنتاج الموشن جرافيك: ماذا يقيس، وماذا يبني، وأي أرقام يلتزم بها، ومتى يتوقف ليسألك.

هي **ليست** تطبيقًا ولا مكتبة برمجية ولا حزمة قوالب. لا يحتوي المستودع على محرّك جاهز، بل يكتب Claude المحرّك والمشاهد والسكربتات لكل مشروع وفق تعليمات المهارة.

القاعدة الأساسية هي أنه **لا يوجد قالب ثابت**. يُستخرج الشكل من الفيديو المرجعي في كل مرة: المهارة تقدّم قواعد المحرّك وأصول الصنعة، والمرجع يقدّم الهوية.

</div>

<a id="features"></a>

## 4. Key Features | أهم المزايا

| Feature | What the skill specifies |
|---|---|
| Reference-derived style | Palette, type, layout, motion, pacing and sound are measured from your video and written to `STYLE.md` |
| Frame-pure rendering | A global `renderFrame(f)` sets the whole picture for frame `f`, so the same frame always looks the same |
| Arabic and RTL | Browser text rendering handles Arabic shaping and mixed-direction text |
| Two approval gates | Work stops for you after the beat sheet and after the self-check |
| Automated checks | Clipped text, overlaps, safe-zone violations, small text and reading time are audited |
| Synthesised sound | Six sound-effect recipes, placed from the same timeline as the picture |
| Claim checking | Factual claims in the script are verified before the build |
| Optional template | You may keep the derived style as your own template at the end |

<div dir="rtl">

| الميزة | ما تحدده المهارة |
|---|---|
| أسلوب مستخرج من المرجع | تُقاس الألوان والخطوط والتخطيط والحركة والإيقاع والصوت من الفيديو وتُكتب في `STYLE.md` |
| تصيير مستقل لكل لقطة | تضبط الدالة <code dir="ltr">renderFrame(f)</code> الصورة كاملة للقطة رقم `f`، فتظهر اللقطة نفسها بالشكل نفسه دائمًا |
| العربية والكتابة من اليمين | يتولى المتصفح تشكيل الحروف العربية والنصوص المختلطة الاتجاه |
| بوابتان للموافقة | يتوقف العمل بانتظارك بعد مخطط المشاهد وبعد الفحص الذاتي |
| فحوص آلية | تُراجع النصوص المقصوصة والتداخل والمناطق الآمنة وحجم النص ومدة القراءة |
| مؤثرات صوتية مولّدة | ست وصفات صوتية توضع وفق التوقيت نفسه الذي تتبعه الصورة |
| التحقق من المعلومات | تُراجع الادعاءات الواردة في النص قبل البناء |
| قالب اختياري | يمكنك في النهاية حفظ الأسلوب المستخرج قالبًا خاصًا بك |

</div>

<a id="why"></a>

## 5. Why Use This Skill? | لماذا تستخدم هذه المهارة؟

Asking for "a cool animated video" usually gives everything fading in at once, equal durations, tiny labels and a blank first frame. The skill names these faults as anti-patterns and replaces them with measurable rules.

- **Consistency:** one specification drives every scene and later videos.
- **Control:** you approve the plan before code is written, and the stills before the final render.
- **Editability:** changing a word, colour or time means changing text files, not repainting footage.
- **Originality:** the skill copies the reference's system, never its creator, wording, scenes or signature assets.

It fits short vertical explainers, kinetic typography and animated reels. It is a poor fit for live-action footage or photorealistic generation.

<div dir="rtl">

حين تطلب «فيديو متحركًا جميلًا» فقط، تحصل غالبًا على عناصر تظهر كلها دفعة واحدة، ومدد متساوية، ونصوص صغيرة، ولقطة أولى فارغة. تصنّف المهارة هذه العيوب ضمن الأنماط الممنوعة وتستبدل بها قواعد قابلة للقياس.

- **الاتساق:** ملف مواصفات واحد يحكم كل المشاهد والفيديوهات اللاحقة.
- **التحكم:** تعتمد الخطة قبل كتابة الكود، وتعتمد اللقطات الثابتة قبل التصيير النهائي.
- **سهولة التعديل:** تغيير كلمة أو لون أو توقيت يعني تعديل ملفات نصية فقط.
- **الأصالة:** تنقل المهارة نظام المرجع، ولا تنسخ صاحبه أو كلماته أو مشاهده أو عناصره المميزة.

تناسب المهارة الفيديوهات الشارحة العمودية القصيرة والنصوص المتحركة والريلز، ولا تناسب التصوير الحي أو توليد المشاهد الواقعية.

</div>

<a id="how-it-works"></a>

## 6. How It Works | كيف تعمل المهارة؟

The method separates **identity** from **engine**. Identity is what the reference looks and feels like. The engine is the set of reusable functions that move things on screen. Your brand and script join them in the middle.

```mermaid
flowchart LR
    ref["Reference video"] --> sty["STYLE.md<br/>derived motion system"]
    you["Your colours, fonts,<br/>logo and script"] --> brand["BRAND.md"]
    sty --> theme["theme.json"]
    brand --> theme
    brand --> time["timeline.json"]
    sty --> time
    theme --> comp["Composition<br/>engine + scenes"]
    time --> comp
    comp --> video["final.mp4"]
```

Two data files hold the decisions. `theme.json` stores colours, type and safe zones. `timeline.json` stores beats, entrances, exits and sound cues. Scenes read from them, so values are not scattered through the code.

<div dir="rtl">

يفصل هذا المنهج بين **الهوية** و**المحرّك**. الهوية هي شكل المرجع وإحساسه، والمحرّك مجموعة دوال قابلة لإعادة الاستخدام تحرّك العناصر على الشاشة، ثم تلتقي بهما هويتك ونصّك.

تُحفظ القرارات في ملفين: يخزّن `theme.json` الألوان والخطوط والمناطق الآمنة، ويخزّن `timeline.json` المقاطع وأوقات الدخول والخروج وإشارات الصوت. تقرأ المشاهد من هذين الملفين، فلا تتناثر القيم داخل الكود.

</div>

<a id="workflow"></a>

## 7. Complete Workflow (Stages 1–7) | سير العمل الكامل في سبع مراحل

![Seven stages with approval gates after stage 4 and stage 6](docs/images/production-pipeline.svg)

| Stage | What happens | Result |
|---|---|---|
| 1. Scaffold | Creates the project folders and four working scripts: extract frames, contact sheet, check, render | Project skeleton |
| 2. Analyse the reference | Extracts frames, transcribes audio, measures the style | `STYLE.md` |
| 3. Intake | Asks once for brand, language, format, voice, topic and script | `BRAND.md` |
| 4. Beat sheet **(gate)** | Writes the script and timing, checks claims, shows rough style frames | `timeline.json` |
| 5. Build | Builds the engine primitives and scenes from the derived identity | `src/` |
| 6. Self-check **(gate)** | Makes a contact sheet and runs geometry, timing, sync and text-direction checks | Reports in `checks/` |
| 7. Render and verify | Exports the MP4, verifies it and offers to save the template | `final.mp4`, `REPORT.md` |

**What a gate means.** Claude shows the evidence and stops until you approve. If you asked for an unattended run, it records the evidence and its default choice in `REPORT.md` and carries on. The evidence itself is never skipped.

```mermaid
flowchart TD
    s1["1. Scaffold"] --> s2["2. Analyse"] --> s3["3. Intake"] --> s4["4. Beat sheet"]
    s4 --> g1{"Approved?"}
    g1 -- "No, revise" --> s4
    g1 -- "Yes" --> s5["5. Build"] --> s6["6. Self-check"]
    s6 --> g2{"Zero issues<br/>and approved?"}
    g2 -- "No, fix" --> s5
    g2 -- "Yes" --> s7["7. Render and verify"]
    s7 --> save{"Save the template?"}
    save -- "Yes" --> tpl["template/ folder"]
    save -- "No" --> fresh["Next reference starts fresh"]
```

<div dir="rtl">

| المرحلة | ما يحدث فيها | الناتج |
|---|---|---|
| 1. التهيئة | إنشاء مجلدات المشروع وأربعة سكربتات عاملة: استخراج اللقطات، ولوحة اللقطات، والفحص، والتصيير | هيكل المشروع |
| 2. تحليل المرجع | استخراج اللقطات وتفريغ الصوت وقياس الأسلوب | `STYLE.md` |
| 3. جمع البيانات | سؤالك مرة واحدة عن الهوية واللغة والمقاس والصوت والموضوع والنص | `BRAND.md` |
| 4. مخطط المشاهد **(بوابة)** | كتابة النص والتوقيت، والتحقق من المعلومات، وعرض تصورات أولية للأسلوب | `timeline.json` |
| 5. البناء | برمجة أدوات المحرّك والمشاهد وفق الهوية المستخرجة | <code dir="ltr">src/</code> |
| 6. الفحص الذاتي **(بوابة)** | إعداد لوحة لقطات وفحص الأبعاد والتوقيت والتزامن واتجاه النص | تقارير في <code dir="ltr">checks/</code> |
| 7. التصيير والتحقق | تصدير ملف MP4 والتحقق منه وعرض حفظ القالب | `final.mp4` و`REPORT.md` |

**معنى البوابة:** يعرض Claude الأدلة ثم يتوقف حتى توافق. وإذا طلبت تشغيلًا دون أسئلة، فإنه يسجّل الأدلة والاختيار الافتراضي في `REPORT.md` ويواصل العمل. أما الأدلة نفسها فلا يتجاوزها أبدًا.

</div>

<a id="architecture"></a>

## 8. Architecture and Rendering Pipeline | المعمارية ومسار التصيير

![Rendering architecture: data files feed a composition, Chromium captures frames, FFmpeg adds sound and encodes](docs/images/architecture.svg)

The composition is a **pure function of the frame number**. Calling `renderFrame(120)` produces frame 120 without playing the first 119. To keep that true, the skill forbids CSS transitions, `Math.random` and `Date`; any variation uses a seeded `rand(n)`.

Each frame is assembled from five layers in a set order:

![Layer stack from background to grain and vignette](docs/images/layer-stack.svg)

The technical details, data schemas and a tested minimal render loop are in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

<div dir="rtl">

التكوين **دالة خالصة في رقم اللقطة**: استدعاء <code dir="ltr">renderFrame(120)</code> ينتج اللقطة 120 دون تشغيل اللقطات السابقة لها. وللحفاظ على ذلك تمنع المهارة انتقالات CSS و`Math.random` و`Date`، وتستخدم الدالة <code dir="ltr">rand(n)</code> ذات البذرة الثابتة عند الحاجة إلى التنويع.

تتكوّن كل لقطة من خمس طبقات بترتيب ثابت: الخلفية، ثم الصور والأيقونات، ثم الرسوم والنصوص، ثم تدريج الألوان، ثم الحبيبات وتعتيم الأطراف.

ستجد التفاصيل التقنية وصيغ البيانات وحلقة تصيير مصغّرة ومجرّبة في [ملف المعمارية](docs/ARCHITECTURE.md).

</div>

<a id="installation"></a>

## 9. Installation and Setup | التثبيت والإعداد

**Claude Code, macOS or Linux.** Clone the repository, then copy the skill into your personal skills folder under the name `SKILL.md`:

```bash
git clone https://github.com/youneselhafili/Claude-Motion-Skill.git
cd Claude-Motion-Skill
mkdir -p ~/.claude/skills/motion-from-reference
cp Claude-motion-skill.md ~/.claude/skills/motion-from-reference/SKILL.md
```

**Claude Code, Windows PowerShell:**

```powershell
git clone https://github.com/youneselhafili/Claude-Motion-Skill.git
cd Claude-Motion-Skill
New-Item -ItemType Directory -Force "$HOME\.claude\skills\motion-from-reference"
Copy-Item Claude-motion-skill.md "$HOME\.claude\skills\motion-from-reference\SKILL.md"
```

**Claude on the web or desktop.** [Download the ready-to-use ZIP](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip) and upload it as it is. The [How to Use guide](docs/USAGE.md#install-claude-app) shows where to upload it and how to test it.

**OpenAI Codex.** The same file works as a Codex skill in `~/.agents/skills/motion-from-reference/SKILL.md`. See [Use the skill with Claude and Codex](docs/CLAUDE-AND-CODEX.md).

<div dir="rtl">

**في Claude Code:** انسخ المستودع بالأوامر أعلاه، ثم ضع ملف المهارة في المجلد <code dir="ltr">&#126;/.claude/skills/motion-from-reference</code> باسم `SKILL.md`. يجب أن يكون اسم الملف مطابقًا تمامًا، وإلا فلن يتعرّف Claude Code عليه.

**في تطبيق Claude على الويب أو سطح المكتب:** [نزّل ملف ZIP الجاهز](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip) وارفعه كما هو. يوضح [دليل الاستخدام](docs/USAGE.md#install-claude-app-ar) مكان الرفع وطريقة التجربة.

**في OpenAI Codex:** يمكن استخدام الملف نفسه بوضعه في <code dir="ltr">&#126;/.agents/skills/motion-from-reference/SKILL.md</code>. راجع [دليل الاستخدام مع Claude وCodex](docs/CLAUDE-AND-CODEX.md).

</div>

<a id="requirements"></a>

## 10. Requirements and Dependencies | المتطلبات والاعتماديات

Installing the skill does **not** install these tools. They must exist on the machine where Claude runs the project.

| Tool | Status | Used for |
|---|---|---|
| Claude with file and command access | Required | Running the workflow |
| FFmpeg | Required | Extracting frames, making contact sheets, encoding, mixing audio |
| Playwright and Chromium | Required for the default renderer | Capturing one image per frame |
| Node.js **or** Python | Required | Running Playwright; the skill does not impose either language |
| Fonts installed locally | Required for your chosen typefaces | Correct text, especially Arabic |
| Whisper: `faster-whisper` or `openai-whisper` | Only when a reference or voice-over needs a transcript | Word-level timings |
| Python | Required if you use Whisper | Running the transcription |
| Text-to-speech | Optional | A voice, if you do not record one |

<div dir="rtl">

تثبيت المهارة **لا** يثبّت هذه الأدوات. يجب أن تكون متوفرة على الجهاز الذي ينفّذ عليه Claude المشروع.

| الأداة | الحالة | الاستخدام |
|---|---|---|
| Claude مع إمكانية الوصول إلى الملفات والأوامر | مطلوب | تنفيذ سير العمل |
| FFmpeg | مطلوب | استخراج اللقطات ولوحة اللقطات والترميز ودمج الصوت |
| Playwright وChromium | مطلوبان لطريقة التصيير الافتراضية | التقاط صورة لكل لقطة |
| Node.js **أو** Python | مطلوب | تشغيل Playwright، ولا تفرض المهارة لغة بعينها |
| خطوط مثبّتة على الجهاز | مطلوبة للخطوط التي تختارها | ظهور النص بشكل صحيح، وخاصة العربي |
| Whisper بإحدى نسختيه | عند الحاجة إلى تفريغ صوت المرجع أو التعليق | توقيت كل كلمة |
| Python | مطلوب عند استخدام Whisper | تشغيل التفريغ الصوتي |
| تحويل النص إلى كلام | اختياري | توفير صوت إذا لم تسجّل صوتك |

</div>

<a id="usage"></a>

## 11. How to Use with Claude | طريقة الاستخدام

1. Open Claude Code in an empty project folder and place your reference video there.
2. Call the skill and describe the video:

   ```text
   /motion-from-reference
   Use reference.mp4 as the style reference.
   Make a 10-second Arabic reel, 1080×1920, 30 fps.
   Topic: start a daily reading habit. Sound effects only, no voice.
   ```

3. Answer the intake questions about brand and script.
4. Read the beat sheet. Check wording, timing and claims, then approve or ask for changes.
5. Read the contact sheet and check report, then approve the render.
6. Watch `output/final.mp4` and read `REPORT.md`.

You can also ask in plain words; Claude may load the skill by itself when the request matches. More prompts and review checklists are in [docs/USAGE.md](docs/USAGE.md).

<div dir="rtl">

1. افتح Claude Code في مجلد مشروع فارغ وضع فيه الفيديو المرجعي.
2. استدعِ المهارة بالأمر <code dir="ltr">/motion-from-reference</code> وصِف الفيديو المطلوب: المرجع والمدة والمقاس واللغة والموضوع والصوت.
3. أجب عن أسئلة الهوية والنص.
4. راجع مخطط المشاهد: الصياغة والتوقيت وصحة المعلومات، ثم وافق أو اطلب تعديلًا.
5. راجع لوحة اللقطات وتقرير الفحص، ثم وافق على التصيير.
6. شاهد الملف <code dir="ltr">output/final.mp4</code> واقرأ `REPORT.md`.

يمكنك أيضًا أن تطلب بكلمات عادية بالعربية، مثل: «استخدم الفيديو المرفق مرجعًا واصنع ريلز عربيًا مدته 10 ثوانٍ عن عادة القراءة اليومية». وتجد أمثلة أخرى في [دليل الاستخدام](docs/USAGE.md).

</div>

<a id="reference-analysis"></a>

## 12. Reference Video Analysis | تحليل الفيديو المرجعي

```mermaid
flowchart TD
    v["Reference video"] --> cuts["FFmpeg scene-cut detection"]
    v --> two["Sample at 2 fps"]
    v --> aud["Audio track"]
    cuts --> q{"Almost no cuts found?"}
    q -- "Yes: blur or whip transitions" --> strip["10 fps strips around<br/>a few transitions"]
    q -- "No" --> m["Measure the frames"]
    strip --> m
    two --> m
    aud --> w["Whisper with<br/>word timings"]
    m --> s["STYLE.md"]
    w --> s
```

`STYLE.md` records seven groups of findings:

- **Identity:** exact colours sampled from frames, closest typefaces, background, texture, radius and shadows.
- **Layout:** margins, grid, and caption, avatar and logo positions.
- **Motion language:** entrances, exits, easing, stagger, camera, transitions, idle motion and overshoot.
- **Pacing:** beat lengths, reading holds, the first three seconds, the call to action and speech rate.
- **Sound:** effect type per entrance, the role of music, and silence.
- **Signature devices:** three to five recognisable moves, marked mandatory or occasional.
- **Forbidden:** things this style never does.

A font cannot be read exactly from a video. The skill therefore names the closest locally installed match, notes its confidence and only offers a download.

**No reference?** Claude offers six directions: dark kinetic, paper collage, minimal Swiss, neon HUD, editorial serif and flat-vector explainer.

<div dir="rtl">

يستخرج Claude اللقطات عند تغيّر المشاهد، ويأخذ عينات بمعدل لقطتين في الثانية. وإذا كانت الانتقالات ضبابية أو خاطفة ولم يكتشف FFmpeg حدودها، يستخرج شرائح بمعدل 10 لقطات في الثانية حول بعض الانتقالات. أما الصوت فيُفرَّغ بواسطة Whisper مع توقيت كل كلمة.

يسجّل `STYLE.md` سبع مجموعات من النتائج:

- **الهوية:** الألوان الدقيقة، وأقرب الخطوط، والخلفية والملمس واستدارة الزوايا والظلال.
- **التخطيط:** الهوامش والشبكة ومواضع النصوص والصورة الشخصية والشعار.
- **لغة الحركة:** الدخول والخروج والتسارع والتتابع والكاميرا والانتقالات وحركة السكون والتجاوز المرن.
- **الإيقاع:** طول المقاطع ومدد القراءة والثواني الثلاث الأولى والدعوة إلى الإجراء وسرعة الكلام.
- **الصوت:** نوع المؤثر لكل دخول ودور الموسيقى ومواضع الصمت.
- **العلامات المميزة:** من ثلاث إلى خمس حركات يُعرف بها الأسلوب، مع بيان الإلزامي منها.
- **الممنوعات:** ما لا يفعله هذا الأسلوب أبدًا.

لا يمكن تحديد الخط بدقة من الفيديو، لذلك يذكر Claude أقرب خط مثبّت على جهازك ودرجة ثقته في التطابق، ولا ينزّل أي خط دون علمك.

**ليس لديك مرجع؟** يعرض Claude ستة اتجاهات للاختيار: حركي داكن، وقصاصات ورقية، وسويسري بسيط، وواجهة نيون، وتحريري بخط مزخرف الأطراف (Serif)، وشرح برسوم مسطّحة.

</div>

<a id="arabic-rtl"></a>

## 13. Arabic Typography and RTL Support | الخط العربي واتجاه الكتابة

Arabic letters change shape according to their neighbours, and Arabic lines often contain English words and numbers. The skill renders through the browser DOM because it handles both correctly, while canvas `fillText` handles them badly.

![Illustration of what mirrors and what stays in an Arabic layout](docs/images/rtl-mirroring.svg)

*Illustration, not rendered output.*

- Text and layout flow mirror. Physical objects do not: a battery keeps its terminal and fill direction.
- English menu paths such as `Settings → Battery` stay left to right.
- Headlines shrink to fit the safe width, but not below 56 px at 1080 px wide. Past that, shorten the copy or use two lines.
- No text goes below 30 px at 1080 px wide.
- Mixed Arabic and English text, and numbers, are checked on real rendered frames.

<div dir="rtl">

تتغيّر أشكال الحروف العربية حسب موقعها، وكثيرًا ما تضم الجملة الواحدة كلمات إنجليزية وأرقامًا. لذلك تعتمد المهارة على عناصر صفحة الويب (DOM) لأنها تعالج الأمرين بصورة صحيحة، بخلاف `fillText` في canvas.

- ينعكس اتجاه النص وترتيب التخطيط، ولا تنعكس الأشياء المادية: يبقى طرف البطارية واتجاه تعبئتها كما هما.
- تبقى مسارات القوائم الإنجليزية مثل <code dir="ltr">Settings → Battery</code> من اليسار إلى اليمين.
- يصغر العنوان ليلائم العرض الآمن، على ألا يقل عن 56 بكسل عند عرض 1080. وإذا لم يكفِ ذلك فاختصر النص أو قسّمه إلى سطرين.
- لا يقل أي نص عن 30 بكسل عند عرض 1080.
- يُفحص ترتيب النص العربي والإنجليزي والأرقام على اللقطات المصيَّرة فعلًا.

الصورة أعلاه رسم توضيحي وليست لقطة من فيديو منتَج.

</div>

<a id="motion-principles"></a>

## 14. Animation and Motion Design Principles | مبادئ التحريك وتصميم الحركة

![Four easing curves used for entrances, exits, state changes and overshoot](docs/images/easing-curves.svg)

| Rule | Value |
|---|---|
| Entrance | `cubic-bezier(0.16,1,0.3,1)`, moving 2–3 properties together |
| Exit | `cubic-bezier(0.6,0,0.9,0.35)`, about half the entrance duration |
| State change | `cubic-bezier(0.65,0,0.35,1)` |
| Overshoot | `cubic-bezier(0.55,0,0.2,1.12)`, or a spring: damping 14, stiffness 140, mass 0.8 |
| Stagger | Words about 0.09 s, list items 0.2–0.25 s, dots and rings about 0.06 s |
| First movement | Within the first 15 frames |
| New visual element | At least every 90 frames |

A fade on its own is forbidden, and nothing enters at the same moment as something else. Linear motion is kept for continuous movement such as rotation, drift and grain. Scenes overlap and the camera stays alive.

**Reading time.** Hold a short phrase for at least 1 second, add 0.25 seconds for each word beyond three, and hold the final line for at least 2 seconds. If time runs out, cut words or beats, never the closing hold.

![Safe zones on a 1080 by 1920 frame, drawn to scale](docs/images/safe-zones.svg)

<div dir="rtl">

| القاعدة | القيمة |
|---|---|
| الدخول | حركة سريعة تهدأ تدريجيًا، مع تحريك خاصيتين أو ثلاث معًا |
| الخروج | نحو نصف مدة الدخول |
| التجاوز المرن | منحنى خاص أو نابض بتخميد 14 وصلابة 140 وكتلة 0.8 |
| التتابع | الكلمات نحو 0.09 ثانية، وعناصر القوائم 0.2–0.25 ثانية، والنقاط والحلقات نحو 0.06 ثانية |
| أول حركة | خلال أول 15 لقطة |
| عنصر بصري جديد | كل 90 لقطة على الأكثر |

قيم المنحنيات الدقيقة في الجدول الإنجليزي أعلاه. يُمنع الاكتفاء بظهور تدريجي بسيط، ولا يدخل عنصران في اللحظة نفسها. تُستخدم الحركة الخطية للحركات المستمرة فقط مثل الدوران والانجراف والحبيبات.

**مدة القراءة:** تبقى العبارة القصيرة ثانية واحدة على الأقل، ويُضاف ربع ثانية لكل كلمة بعد الكلمة الثالثة، ويبقى السطر الأخير ثانيتين على الأقل. إذا ضاق الوقت فاحذف كلمات أو مقاطع، ولا تقتطع من مدة بقاء الخاتمة.

**المنطقة الآمنة** لمقاس 1080×1920 تمتد أفقيًا من 60 إلى 1020 وعموديًا من 90 إلى 1650، لأن أزرار المنصات ونصوصها تغطي أسفل الشاشة ويمينها.

</div>

<a id="audio"></a>

## 15. Audio and Sound Effects | الصوت والمؤثرات الصوتية

```mermaid
flowchart LR
    tl["timeline.json<br/>sound cues"] --> syn["Synthesise effects<br/>Web Audio or FFmpeg"]
    tl --> pic["Rendered frames"]
    syn --> mix["FFmpeg mix"]
    mus["Licensed music<br/>optional"] --> mix
    voice["Voice, optional<br/>mixed last"] --> mix
    pic --> enc["Encode H.264 + AAC"]
    mix --> enc
    enc --> ver["Verify sync and peak level"]
```

- **Effects:** thud, tick, pop, whoosh, chime and plug, each adjustable by weight. Every entrance has a cue.
- **Sync:** effects land within one frame of their cue. A whoosh sounds about 0.1 s late because it fades in, so it starts one ramp earlier.
- **Voice:** your recording, text-to-speech or none. It is mixed last and never time-stretched.
- **Music:** none by default. Without a source, the video uses effects only and `REPORT.md` says so. Unlicensed music is never used.
- **Level:** the final peak is about −1.5 dB, without clipping.

<div dir="rtl">

- **المؤثرات:** ست وصفات هي الارتطام (thud) والنقرة (tick) والفرقعة (pop) والاندفاع (whoosh) والرنين (chime) والتوصيل (plug)، ويمكن ضبط ثقل كل منها. لكل دخول إشارة صوتية.
- **التزامن:** يقع المؤثر في موعده بفارق لا يتجاوز لقطة واحدة. ولأن صوت الاندفاع يبدأ متدرجًا ويبدو متأخرًا نحو 0.1 ثانية، فإنه يُشغَّل مبكرًا بالمقدار نفسه.
- **التعليق الصوتي:** تسجيلك أو صوت مولّد أو دون صوت. يُدمج أخيرًا ولا تُغيَّر سرعته أبدًا.
- **الموسيقى:** لا تُضاف تلقائيًا. إذا لم يتوفر مصدر لها يُكتفى بالمؤثرات ويُذكر ذلك في `REPORT.md`. لا تُستخدم موسيقى غير مرخّصة أبدًا.
- **المستوى:** تبلغ الذروة النهائية نحو ‎−1.5 dB دون تشويه.

</div>

<a id="rendering"></a>

## 16. Video Rendering and Export | تصيير الفيديو وتصديره

| Setting | Default |
|---|---|
| Container and video codec | MP4, H.264, CRF about 17 |
| Audio codec | AAC |
| Resolution | 1080×1920 |
| Frame rate | 30 fps; 60 only for heavy, fast motion |
| Peak audio | About −1.5 dB |

You can verify an export yourself:

```bash
# Duration, resolution and frame rate
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of default=noprint_wrappers=1 output/final.mp4

# Peak audio level (look for max_volume)
ffmpeg -hide_banner -i output/final.mp4 -af volumedetect -vn -f null -
```

Then look at the first frame, which must already show the hook because it becomes the thumbnail, and at the last frame, which must hold the closing line.

<div dir="rtl">

الإعداد الافتراضي: ملف MP4 بترميز H.264 وجودة CRF تقارب 17، وصوت AAC، ومقاس 1080×1920، و30 لقطة في الثانية. يُستخدم معدل 60 لقطة للحركة السريعة الكثيفة فقط.

يمكنك التحقق بنفسك بالأمرين أعلاه: يعرض الأول المدة والمقاس ومعدل اللقطات، ويعرض الثاني أعلى مستوى للصوت في السطر `max_volume`. بعد ذلك انظر إلى اللقطة الأولى، إذ يجب أن تُظهر العبارة الافتتاحية لأنها ستكون الصورة المصغّرة، ثم إلى اللقطة الأخيرة، إذ يجب أن تحمل عبارة الختام.

</div>

<a id="examples"></a>

## 17. Examples and Demonstrations | الأمثلة والعروض

> [!IMPORTANT]
> This repository does not yet contain a video rendered by the skill. The picture below is an **illustration** of a plan, not a demonstration of output.

![Illustration of a four-beat, ten-second Arabic reel](docs/images/example-beats.svg)

The example is a 10-second Arabic reel about daily reading. It shows a 3-second hook, two short explaining beats and a 2.6-second closing. The full `timeline.json` and further sample briefs are in [docs/EXAMPLES.md](docs/EXAMPLES.md).

<div dir="rtl">

**تنبيه:** لا يحتوي المستودع حتى الآن على فيديو أنتجته المهارة. الصورة أعلاه **رسم توضيحي** للخطة وليست عرضًا لنتيجة فعلية.

المثال ريلز عربي مدته 10 ثوانٍ عن القراءة اليومية: افتتاحية من 3 ثوانٍ، ومقطعان قصيران للشرح، وخاتمة مدتها 2.6 ثانية. ستجد ملف `timeline.json` الكامل وأمثلة أخرى في [ملف الأمثلة](docs/EXAMPLES.md).

</div>

<a id="structure"></a>

## 18. Project Structure | هيكل المشروع

**This repository:**

```text
Claude-Motion-Skill/
├── Claude-motion-skill.md     The skill itself
├── README.md                  This page
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE                    MIT License
├── .gitignore
├── .github/                   Release workflow and release notes
├── scripts/
│   └── build_skill_zip.py     Builds the ZIP for Claude
└── docs/
    ├── INSTALLATION.md
    ├── USAGE.md
    ├── CLAUDE-AND-CODEX.md
    ├── ARCHITECTURE.md
    ├── EXAMPLES.md
    └── images/                SVG diagrams and illustrations
```

**The video project Claude creates in Stage 1:**

```text
project/
├── reference/   video, frames/, transcript.txt, STYLE.md
├── brand/       BRAND.md, logo/, fonts/
├── assets/      icons/, images/, sfx/, manifest.md
├── src/         engine.js, index.html, scenes/, timeline.json, theme.json
├── scripts/     extract-frames, contact-sheet, check, render
├── checks/      contact sheets and check reports
├── output/      drafts/, final.mp4
├── NOVELTY.md   forms already used, so the next video differs
└── REPORT.md    specifications, checks, default choices, skipped items
```

<div dir="rtl">

يعرض المخطط الأول ملفات هذا المستودع: ملف المهارة، والتوثيق، والصور داخل <code dir="ltr">docs/images</code>. ويعرض المخطط الثاني المجلدات التي ينشئها Claude لكل فيديو جديد في المرحلة الأولى، وهي ليست جزءًا من المستودع.

أهم ملفات مشروع الفيديو: `STYLE.md` لنظام الحركة، و`BRAND.md` لهويتك، و`timeline.json` للتوقيت، و`theme.json` للشكل، و`REPORT.md` لنتائج التحقق والاختيارات الافتراضية، و`NOVELTY.md` لسجل الأشكال المستخدمة حتى لا يكررها الفيديو التالي.

</div>

<a id="configuration"></a>

## 19. Configuration and Customization | الإعداد والتخصيص

Visual settings live in `theme.json`. The values below are the example from the skill, not a preset you must use:

```json
{
  "palette": { "bg": "#1b1e29", "card": "#303441",
               "text": "#eceae6", "accent": "#ff7500" },
  "type": { "headline": "Alexandria", "headline_weight": 800,
            "body": "Cairo", "headline_px": 96, "min_text_px": 30 },
  "radius_px": 28, "safe": { "x": [60, 1020], "y": [90, 1650] }
}
```

| To change | Edit or ask for |
|---|---|
| Colours, type, corner radius | `theme.json` |
| Wording, timing, sounds | `timeline.json`, then review the beat sheet again |
| Size or frame rate | The format you give at intake |
| Overall style | A different reference video |
| Reuse in later videos | "Save this template" at the end of Stage 7 |

A saved template contains `STYLE.md`, `theme.json`, the engine, the scenes and a README.

<div dir="rtl">

إعدادات الشكل موجودة في `theme.json`، والقيم أعلاه مثال وارد في المهارة وليست قالبًا مفروضًا.

| لتغيير | عدّل أو اطلب |
|---|---|
| الألوان والخطوط واستدارة الزوايا | `theme.json` |
| الصياغة والتوقيت والأصوات | `timeline.json`، ثم راجع مخطط المشاهد من جديد |
| المقاس أو معدل اللقطات | المقاس الذي تحدده عند جمع البيانات |
| الأسلوب كاملًا | فيديو مرجعي مختلف |
| إعادة الاستخدام لاحقًا | اطلب حفظ القالب في نهاية المرحلة السابعة |

يحتوي القالب المحفوظ على `STYLE.md` و`theme.json` والمحرّك والمشاهد وملف README.

</div>

<a id="troubleshooting"></a>

## 20. Troubleshooting | حل المشكلات

| Problem | Likely cause | What to do |
|---|---|---|
| `/motion-from-reference` is missing | Wrong folder or filename | The path must end in `motion-from-reference/SKILL.md`; run `/reload-skills` |
| Upload to the Claude app fails | Wrong ZIP, or a hand-made one with the top-level `version` field | Use the [ready-to-use ZIP](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip); see [installation problems](docs/USAGE.md#installation-problems) |
| Whisper crashes on Windows | Console text encoding | Set `PYTHONUTF8=1` before running it |
| Almost no scene cuts found | Blur or whip transitions | Use 10 fps strips around several transitions |
| Arabic letters appear separated | Text drawn on canvas, or a font without Arabic | Use DOM text and an installed Arabic font |
| Headline is cut off | Copy too long for the safe width | Shorten it or split it into two lines |
| First frame is blank | Entrances start at frame 0 | Begin them about 6 frames early |
| Whoosh feels late | Its fade-in ramp | Start it about 0.1 s earlier |
| Frames differ between renders | CSS transitions, `Math.random` or `Date` | Compute every value from the frame number |

<div dir="rtl">

| المشكلة | السبب المرجّح | الحل |
|---|---|---|
| الأمر <code dir="ltr">/motion-from-reference</code> غير موجود | خطأ في اسم المجلد أو الملف | يجب أن ينتهي المسار بـ <code dir="ltr">motion-from-reference/SKILL.md</code>، ثم نفّذ <code dir="ltr">/reload-skills</code> |
| فشل الرفع إلى تطبيق Claude | ملف ZIP غير صحيح، أو ملف مُعدّ يدويًا فيه الحقل `version` في الأعلى | استخدم [ملف ZIP الجاهز](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip)، وراجع [مشكلات التثبيت](docs/USAGE.md#installation-problems-ar) |
| توقف Whisper على Windows | ترميز نصوص الطرفية | اضبط <code dir="ltr">PYTHONUTF8=1</code> قبل التشغيل |
| لم تُكتشف حدود المشاهد | انتقالات ضبابية أو خاطفة | استخدم شرائح بمعدل 10 لقطات في الثانية |
| الحروف العربية منفصلة | رسم النص على canvas أو خط لا يدعم العربية | استخدم نص DOM وخطًا عربيًا مثبّتًا |
| العنوان مقصوص | النص أطول من العرض الآمن | اختصره أو قسّمه إلى سطرين |
| اللقطة الأولى فارغة | يبدأ الدخول عند اللقطة صفر | ابدأه قبل ذلك بنحو 6 لقطات |
| صوت الاندفاع متأخر | بدايته المتدرجة | قدّمه نحو 0.1 ثانية |
| اختلاف اللقطات بين تصيير وآخر | انتقالات CSS أو `Math.random` أو `Date` | احسب كل قيمة من رقم اللقطة |

</div>

<a id="faq"></a>

## 21. Frequently Asked Questions (FAQ) | الأسئلة الشائعة

**Do I need After Effects or an AI video generator?** No. Frames are drawn by code.

**Do I need to know how to program?** You do not write the code, but you should be comfortable installing tools and running a few commands.

**Will it copy my reference?** No. It takes the system of colour, rhythm and movement. It must not copy the creator, face, handle, wording, exact scenes or signature assets.

**Can I make videos in other sizes?** Yes. State the size at intake. The published safe zones are for 1080×1920, so other formats need their own; minimum text size scales with width.

**Does it work without a voice?** Yes. Effects-only is a supported choice.

**Can Claude run without stopping for approval?** Yes, if you ask. It logs the evidence and its choices in `REPORT.md`.

**How long does a render take?** It depends on duration, frame rate, scene complexity and your machine. This project has no benchmark to quote.

<div dir="rtl">

**هل أحتاج إلى After Effects أو مولّد فيديو؟** لا، فاللقطات تُرسم بالكود.

**هل يجب أن أجيد البرمجة؟** لن تكتب الكود بنفسك، لكن يُفضّل أن تكون قادرًا على تثبيت الأدوات وتشغيل بعض الأوامر.

**هل تنسخ المهارة الفيديو المرجعي؟** لا. تأخذ نظام الألوان والإيقاع والحركة، ولا يجوز لها نسخ صاحب الفيديو أو وجهه أو حسابه أو كلماته أو مشاهده أو عناصره المميزة.

**هل يمكن إنتاج مقاسات أخرى؟** نعم، حدّد المقاس عند جمع البيانات. المناطق الآمنة المذكورة خاصة بمقاس 1080×1920، لذلك تحتاج المقاسات الأخرى إلى مناطق خاصة بها، ويتناسب الحد الأدنى للنص مع العرض.

**هل تعمل دون تعليق صوتي؟** نعم، يمكن الاكتفاء بالمؤثرات.

**هل يمكن أن يعمل Claude دون التوقف للموافقة؟** نعم إذا طلبت ذلك، ويسجّل عندها الأدلة واختياراته في `REPORT.md`.

**كم يستغرق التصيير؟** يعتمد ذلك على المدة ومعدل اللقطات وتعقيد المشاهد وجهازك. لا توجد لدى المشروع قياسات أداء منشورة.

</div>

<a id="limitations"></a>

## 22. Limitations and Important Notes | القيود والملاحظات المهمة

- The skill is a set of instructions. Results depend on the model, the reference, your tools and your review.
- Dependencies are not bundled or installed automatically.
- The environment must be able to run Chromium and FFmpeg. Some hosted environments may not allow this.
- Fonts identified from a video are the closest matches, not confirmed identifications.
- The safe zones are approximate. Platforms change their interfaces, so preview before publishing.
- The published safe rectangle reaches x = 1020, while the right-hand interface band begins near x = 960. Keep critical text left of 960 wherever buttons appear.
- You are responsible for rights to the reference, logos, fonts, music and voice. Record asset sources in `assets/manifest.md`.
- Never present invented numbers, interfaces or results as real. Mark example figures on screen, for instance with «مثلًا».

<div dir="rtl">

- المهارة مجموعة تعليمات، وتعتمد النتيجة على النموذج والمرجع والأدوات ومراجعتك.
- الأدوات المطلوبة غير مرفقة ولا تُثبَّت تلقائيًا.
- يجب أن تسمح بيئة العمل بتشغيل Chromium وFFmpeg، وقد لا تسمح بذلك بعض البيئات المستضافة.
- الخطوط المستنتجة من الفيديو هي الأقرب شبهًا، وليست تحديدًا مؤكدًا.
- المناطق الآمنة تقريبية. تغيّر المنصات واجهاتها، لذلك عاين الفيديو قبل نشره.
- يصل الإطار الآمن إلى x = 1020 بينما يبدأ شريط الأزرار الأيمن قرب x = 960. ضع النصوص المهمة قبل 960 حيث تظهر الأزرار.
- أنت مسؤول عن حقوق المرجع والشعارات والخطوط والموسيقى والصوت. سجّل مصادر العناصر في <code dir="ltr">assets/manifest.md</code>.
- لا تعرض أرقامًا أو واجهات أو نتائج مختلقة على أنها حقيقية، وضع على الأرقام التوضيحية علامة مثل «مثلًا».

</div>

<a id="roadmap"></a>

## 23. Roadmap | خارطة الطريق

These are proposals, not promises, and have no dates:

- [ ] Add a real rendered demo with its project files and usage rights.
- [ ] Add safe-zone guidance for square and landscape formats.

Ideas are welcome through [GitHub Issues](https://github.com/youneselhafili/Claude-Motion-Skill/issues).

<div dir="rtl">

هذه مقترحات وليست وعودًا، ولا ترتبط بمواعيد:

- إضافة عرض حقيقي منتَج بالمهارة مع ملفات مشروعه وحقوق استخدامه.
- إضافة إرشادات المناطق الآمنة للمقاسين المربع والأفقي.

نرحّب باقتراحاتك عبر [صفحة المشكلات والاقتراحات](https://github.com/youneselhafili/Claude-Motion-Skill/issues).

</div>

<a id="contributing"></a>

## 24. Contributing | المساهمة

Bug reports, documentation fixes, Arabic corrections and tested improvements to the skill are welcome. Work on a branch, keep each pull request to one subject, and update English and Arabic together. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

<div dir="rtl">

نرحّب بالبلاغات عن الأخطاء وتحسين التوثيق وتصحيح العربية والتعديلات المجرّبة على المهارة. اعمل على فرع مستقل، واجعل كل طلب دمج لموضوع واحد، وحدّث النصين العربي والإنجليزي معًا. ابدأ بقراءة [دليل المساهمة](CONTRIBUTING.md).

</div>

<a id="license"></a>

## 25. License | الترخيص

Claude Motion Skill is released under the [MIT License](LICENSE). Copyright © 2026 Younes El Hafili.

| You may | You must | Keep in mind |
|---|---|---|
| Use it privately or commercially | Include the copyright notice and the license text in copies or substantial portions | It comes "as is", without any warranty |
| Copy, modify and redistribute it | | The author is not liable for claims or damages |
| Sell or sublicense copies | | |

The license covers this repository. FFmpeg, Playwright, Chromium, Whisper, fonts, music and reference videos have their own terms, and the MIT License gives you no rights to them. This table is a summary; the [LICENSE](LICENSE) file is the binding text.

<div dir="rtl">

مشروع Claude Motion Skill منشور بموجب [رخصة MIT](LICENSE). حقوق النشر © 2026 محفوظة لـ Younes El Hafili.

| يحق لك | يجب عليك | انتبه إلى |
|---|---|---|
| استخدامه استخدامًا شخصيًا أو تجاريًا | إرفاق إشعار حقوق النشر ونص الرخصة مع النسخ أو الأجزاء الجوهرية منه | يُقدَّم المشروع «كما هو» دون أي ضمان |
| نسخه وتعديله وإعادة توزيعه | | لا يتحمل المؤلف مسؤولية المطالبات أو الأضرار |
| بيع نسخ منه أو منح ترخيص فرعي لها | | |

تشمل الرخصة محتوى هذا المستودع فقط. أما FFmpeg وPlaywright وChromium وWhisper والخطوط والموسيقى والفيديوهات المرجعية فلها شروطها الخاصة، ولا تمنحك رخصة MIT أي حقوق فيها. هذا الجدول ملخص للتوضيح، والنص المعتمد هو ملف [LICENSE](LICENSE).

</div>

<a id="credits"></a>

## 26. Author and Credits | المؤلف والشكر

Created and maintained by [@youneselhafili](https://github.com/youneselhafili).

The workflow relies on work by the [FFmpeg](https://ffmpeg.org/), [Playwright](https://playwright.dev/), [Chromium](https://www.chromium.org/), [faster-whisper](https://github.com/SYSTRAN/faster-whisper) and [OpenAI Whisper](https://github.com/openai/whisper) projects. Claude is a product of [Anthropic](https://www.anthropic.com/). These names belong to their owners and do not imply endorsement.

<div dir="rtl">

أنشأ المشروع ويشرف عليه [‎@youneselhafili](https://github.com/youneselhafili).

يعتمد سير العمل على مشاريع FFmpeg وPlaywright وChromium وfaster-whisper وOpenAI Whisper، وClaude منتج من شركة Anthropic. هذه الأسماء ملك لأصحابها، وذكرها لا يعني اعتمادهم للمشروع.

</div>

<p align="center"><a href="#top">Back to top | العودة إلى الأعلى</a></p>
