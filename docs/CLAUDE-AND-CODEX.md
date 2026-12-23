# Use the skill with Claude and Codex | استخدام المهارة مع Claude وCodex

[Back to README](../README.md) · [Installation](INSTALLATION.md) · [Usage](USAGE.md) · [Architecture](ARCHITECTURE.md) · [Examples](EXAMPLES.md)

`Claude-motion-skill.md` is a set of instructions, not a program. You copy it into a folder that your AI tool reads, under the name `SKILL.md`. Then you call it by its identifier, `motion-from-reference`.

| Tool | Where the file goes | How to call it |
|---|---|---|
| Claude Code | `~/.claude/skills/motion-from-reference/SKILL.md` | `/motion-from-reference` |
| Claude on the web or desktop | Upload the [ready-to-use ZIP](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip) | Type `/` and pick it, or describe the task |
| Codex CLI, IDE extension and desktop app | `~/.agents/skills/motion-from-reference/SKILL.md` | `$motion-from-reference` in the CLI and IDE extension |

First, get the file:

```bash
git clone https://github.com/youneselhafili/Claude-Motion-Skill.git
cd Claude-Motion-Skill
```

## Claude Code

macOS or Linux:

```bash
mkdir -p ~/.claude/skills/motion-from-reference
cp Claude-motion-skill.md ~/.claude/skills/motion-from-reference/SKILL.md
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills\motion-from-reference"
Copy-Item Claude-motion-skill.md "$HOME\.claude\skills\motion-from-reference\SKILL.md"
```

Open Claude Code in the folder that holds your reference video and write:

```text
/motion-from-reference
Reference: ./reference.mp4
Make a 10-second Arabic reel, 1080×1920, 30 fps, sound effects only.
```

If the command is missing, run `/reload-skills`.

## Claude on the web or desktop

The skill runs in the cloud here, so nothing is copied to your computer. [Download the ready-to-use ZIP](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip) and [upload it](USAGE.md#install-claude-app). Turn the skill on, attach your reference video to a chat and describe the video you want.

The cloud environment may lack Chromium, FFmpeg or Whisper. If the render cannot run there, use Claude Code or Codex on your computer.

## Codex

macOS or Linux:

```bash
mkdir -p ~/.agents/skills/motion-from-reference
cp Claude-motion-skill.md ~/.agents/skills/motion-from-reference/SKILL.md
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills\motion-from-reference"
Copy-Item Claude-motion-skill.md "$HOME\.agents\skills\motion-from-reference\SKILL.md"
```

To share the skill with everyone who works on one repository, put it in `.agents/skills/motion-from-reference/SKILL.md` inside that repository instead.

Open Codex in the folder that holds your reference video and write:

```text
$motion-from-reference
Reference: ./reference.mp4
Make a 10-second Arabic reel, 1080×1920, 30 fps, sound effects only.
Stop at both approval gates and wait for my answer.
```

- Run `/skills` or type `$` to check that the skill is listed. If it is missing, restart Codex.
- Call the skill by name. Codex can choose skills by itself, but naming it is more reliable.
- Codex may ask permission to install packages or use the network.
- Codex cloud: OpenAI's skills page does not say whether skills in this form work there, so use a local Codex.

**What was tested:** Codex CLI 0.180.0 on Linux finds the skill from the original, unedited file. A full video has not been produced with Codex yet, and the Windows commands have not been run.

## Same rules in both tools

- Install FFmpeg, Playwright and Chromium first. See [requirements](INSTALLATION.md#3-install-the-production-tools).
- Expect two stops for approval: after the beat sheet and after the stills.
- The finished video is `output/final.mp4`, with a report in `REPORT.md`.
- When the skill is updated, copy the file again.

Official documentation: [Claude Code skills](https://code.claude.com/docs/en/skills) · [Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Codex skills](https://learn.chatgpt.com/docs/build-skills)

---

<div dir="rtl">

## الشرح بالعربية

الملف `Claude-motion-skill.md` مجموعة تعليمات وليس برنامجًا. تنسخه إلى مجلد تقرؤه أداة الذكاء الاصطناعي وتسمّيه `SKILL.md`، ثم تستدعيه بمعرّفه `motion-from-reference`.

| الأداة | مكان الملف | طريقة الاستدعاء |
|---|---|---|
| Claude Code | <code dir="ltr">&#126;/.claude/skills/motion-from-reference/SKILL.md</code> | <code dir="ltr">/motion-from-reference</code> |
| Claude على الويب أو سطح المكتب | ارفع [ملف ZIP الجاهز](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip) | اكتب <code dir="ltr">/</code> واختره، أو صِف المهمة |
| Codex في الطرفية أو المحرر أو سطح المكتب | <code dir="ltr">&#126;/.agents/skills/motion-from-reference/SKILL.md</code> | <code dir="ltr">$motion-from-reference</code> في الطرفية والمحرر |

### مع Claude Code

1. نفّذ أوامر النسخ الموجودة أعلاه في قسم Claude Code.
2. افتح Claude Code في المجلد الذي يحتوي على الفيديو المرجعي.
3. اكتب <code dir="ltr">/motion-from-reference</code> ثم صِف الفيديو المطلوب.
4. إذا لم يظهر الأمر فنفّذ <code dir="ltr">/reload-skills</code>.

### مع Claude على الويب أو سطح المكتب

تعمل المهارة هنا في السحابة. [نزّل ملف ZIP الجاهز](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip) و[ارفعه](USAGE.md#install-claude-app-ar) وفعّل المهارة، ثم أرفق الفيديو المرجعي بالمحادثة وصِف ما تريد. قد لا تتوفر في السحابة أدوات مثل Chromium أو FFmpeg، وعندها استخدم Claude Code أو Codex على جهازك.

### مع Codex

1. نفّذ أوامر النسخ الموجودة أعلاه في قسم Codex. المجلد هنا هو <code dir="ltr">.agents</code> وليس <code dir="ltr">.claude</code>.
2. افتح Codex في المجلد الذي يحتوي على الفيديو المرجعي.
3. اكتب <code dir="ltr">$motion-from-reference</code> ثم صِف الفيديو، واطلب منه التوقف عند بوابتي الموافقة.
4. للتأكد من ظهور المهارة نفّذ <code dir="ltr">/skills</code>، وإذا لم تجدها فأعد تشغيل Codex.

قد يطلب Codex إذنك لتثبيت الحزم أو استخدام الشبكة. ولا توضح صفحة المهارات لدى OpenAI هل تعمل المهارات بهذه الصورة في Codex السحابي، لذلك استخدم النسخة المحلية.

**ما جرى اختباره:** يتعرّف Codex CLI بالإصدار 0.180.0 على Linux على المهارة من الملف الأصلي دون تعديل. لم يُنتَج فيديو كامل بواسطة Codex بعد، ولم تُجرَّب أوامر Windows.

### قواعد مشتركة

- ثبّت FFmpeg وPlaywright وChromium أولًا.
- سيتوقف العمل مرتين لطلب موافقتك: بعد مخطط المشاهد وبعد اللقطات الثابتة.
- ستجد الفيديو النهائي في <code dir="ltr">output/final.mp4</code> والتقرير في `REPORT.md`.
- عند تحديث المهارة انسخ الملف من جديد.

</div>

---

Released under the [MIT License](../LICENSE) | منشور برخصة MIT
