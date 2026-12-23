# Usage guide

[Back to README](../README.md) · [Installation](INSTALLATION.md) · [Architecture](ARCHITECTURE.md) · [Examples](EXAMPLES.md)

<div dir="rtl">

**ملخص بالعربية:** ابدأ [بالتثبيت](#install-ar)، ثم جهّز الفيديو المرجعي وهويتك ونصّك، ثم استدعِ <code dir="ltr">/motion-from-reference</code>. سيتوقف Claude مرتين لطلب موافقتك: بعد مخطط المشاهد، وبعد لوحة اللقطات وتقرير الفحص. لا توافق في المرة الأولى قبل مراجعة الصياغة والتوقيت والمعلومات، ولا في الثانية قبل التأكد من سلامة النص العربي وخلو التقرير من المشكلات.

</div>

<a id="install"></a>

## Install

[الشرح بالعربية](#install-ar) · [Installation problems](#installation-problems)

<a id="install-claude-app"></a>

### Claude on the web or desktop

1. Open the [latest release](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest).
2. Under **Assets**, download **`claude-motion-skill-for-claude.zip`**, or use this [direct download link](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip). Do not extract or rename it, and do not choose "Source code".
3. Open [Claude](https://claude.ai) in a browser, or the desktop app.
4. Go to **Settings > Capabilities** and turn on **Code execution and file creation**. Skills need it.
5. Click **Plugins** in the sidebar, choose **Add**, then **Upload plugin**, and select the ZIP. If your sidebar shows **Customize** instead, go to **Customize > Skills**, click **+**, then **Create skill** and **Upload a skill**.
6. Find `motion-from-reference` in your list and make sure it is turned on.
7. Test it. Start a new chat and send:

   ```text
   Use the motion-from-reference skill. List its seven stages and its two approval gates. Do not make a video yet.
   ```

   It works if Claude names Scaffold, Analyse, Intake, Beat sheet, Build, Self-check and Render, with gates at the beat sheet and the self-check.

On Team and Enterprise plans, an owner controls whether members may upload skills.

### Claude Code

Extract the same ZIP into your skills folder. Nothing needs renaming.

macOS or Linux:

```bash
mkdir -p ~/.claude/skills
curl -fL -o /tmp/claude-motion-skill.zip https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip
unzip -o /tmp/claude-motion-skill.zip -d ~/.claude/skills
```

Windows PowerShell:

```powershell
Invoke-WebRequest https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip -OutFile "$env:TEMP\claude-motion-skill.zip"
Expand-Archive -Force "$env:TEMP\claude-motion-skill.zip" "$HOME\.claude\skills"
```

The file must end up at `~/.claude/skills/motion-from-reference/SKILL.md`. Call it with `/motion-from-reference`.

### OpenAI Codex

The `SKILL.md` in the ZIP also works in Codex. Use the same commands with `~/.agents/skills` in place of `~/.claude/skills`, so the file ends up at `~/.agents/skills/motion-from-reference/SKILL.md`. Call it with `$motion-from-reference`.

You can also copy the original file by hand, as described in [Use the skill with Claude and Codex](CLAUDE-AND-CODEX.md#codex).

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

<a id="installation-problems"></a>

## Installation problems

[الشرح بالعربية](#installation-problems-ar)

Start with the quick fix, because it solves most cases: download `claude-motion-skill-for-claude.zip` again from the [latest release](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest) and upload that file without opening or renaming it. The steps below also help if you build your own ZIP.

A correct ZIP contains exactly this:

```text
claude-motion-skill-for-claude.zip
└── motion-from-reference/
    └── SKILL.md
```

To see what is inside a ZIP, run `unzip -l claude-motion-skill-for-claude.zip` on macOS or Linux, or open it in File Explorer on Windows.

### "Plugin failed validation"

**Likely cause:** Claude rejected the contents of the ZIP. This is a general message, and Claude's help pages do not explain it. With this skill, the usual reasons are uploading GitHub's "Source code" ZIP, or a hand-made ZIP that still has the top-level `version` line.

1. Read any detail shown with the message.
2. Check that the file you chose is `claude-motion-skill-for-claude.zip`.
3. Download it again from the release and upload it.
4. If you made your own ZIP, compare it with the four sections that follow.

**Check:** the upload finishes and `motion-from-reference` appears in your list.

### Missing `SKILL.md`

**Likely cause:** the file still has another name, such as `Claude-motion-skill.md`, `skill.md.txt` or `SKILL (1).md`.

1. Turn on file extensions in your file manager so that you see the full name.
2. Rename the file to exactly `SKILL.md`.
3. Put it in a folder named `motion-from-reference` and compress that folder again.

**Check:** the listing of the ZIP shows `motion-from-reference/SKILL.md`.

### Invalid YAML frontmatter

**Likely cause:** the header at the top of `SKILL.md` was edited, or has a field Claude does not accept. The accepted fields are `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`.

1. Make sure the very first line is `---`, and that another `---` closes the header.
2. Replace the top-level `version: 3.0.0` line with these two lines, keeping the two spaces:

   ```yaml
   metadata:
     version: "3.0.0"
   ```

3. Use spaces, not tabs, and save the file as UTF-8 text.

**Check:** in a clone of the repository, `python3 scripts/build_skill_zip.py` finishes without an error. For your own file, the [`skills-ref`](https://github.com/agentskills/agentskills/tree/main/skills-ref) tool prints `Valid skill` when you run `skills-ref validate ./motion-from-reference`.

### Invalid skill name or description

**Likely cause:** the name or description was changed and breaks a rule.

1. Set the name back to `motion-from-reference`. A name may use only lowercase letters, numbers and hyphens, up to 64 characters, and must match the folder name.
2. Keep the description to 1,024 characters or fewer, and remove any `<` or `>`.
3. Compress the folder and upload it again.

**Check:** the folder name and the `name` line are identical, and the upload is accepted.

### Incorrect ZIP folder structure

**Likely cause:** `SKILL.md` sits directly in the ZIP, or there is an extra folder around `motion-from-reference`. This happens when you compress the file instead of the folder, or extract and compress again.

1. Create a folder named `motion-from-reference` with only `SKILL.md` inside.
2. Compress the **folder**, not the file. On macOS, right-click it and choose **Compress**. On Windows, right-click it and choose **Compress to ZIP file** or **Send to > Compressed folder**.
3. Upload the new ZIP.

**Check:** the listing starts with `motion-from-reference/`, with no folder above it.

### ZIP upload failure

**Likely cause:** skills are not available on your account yet, the download is incomplete, or your browser extracted it. Safari on macOS can extract ZIP files automatically.

1. Turn on **Settings > Capabilities > Code execution and file creation**.
2. Check that your download is still a `.zip` file. In Safari, turn off **Settings > General > Open "safe" files after downloading**, then download again.
3. On a Team or Enterprise plan, ask an owner whether members may upload skills.
4. Reload Claude, or try another browser, and upload again.

**Check:** `unzip -t claude-motion-skill-for-claude.zip` reports no errors, and the upload finishes.

### The skill does not appear after installation

**Likely cause:** the list has not refreshed, you are in a different account or organization, or in Claude Code or Codex the file is in the wrong folder.

1. **Claude on the web or desktop:** reload the page or restart the app, check the account you are using, then open **Plugins** and look under **Your plugins**.
2. **Claude Code:** check that `~/.claude/skills/motion-from-reference/SKILL.md` exists, then run `/reload-skills`.
3. **Codex:** check that `~/.agents/skills/motion-from-reference/SKILL.md` exists, then restart Codex.

**Check:** `motion-from-reference` is listed in Claude, after typing `/` in Claude Code, or after `/skills` in Codex.

### The skill does not activate when requested

**Likely cause:** it is turned off, the chat began before you installed it, or the request did not clearly match the skill.

1. Make sure the skill is turned on.
2. Start a **new** chat.
3. Name it: "Use the motion-from-reference skill". In Claude Code write `/motion-from-reference`, and in Codex `$motion-from-reference`.
4. Say that you have a reference video and want a new video in its style.

**Check:** send the test message from [step 7](#install-claude-app). Claude should name the seven stages and two gates.

### Problems while making a video

For rendering, fonts, sound and timing, see [Troubleshooting](../README.md#troubleshooting) in the README.

---

<div dir="rtl">

<a id="install-ar"></a>

## التثبيت

<a id="install-claude-app-ar"></a>

### Claude على الويب أو سطح المكتب

1. افتح صفحة [أحدث إصدار](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest).
2. من قسم **Assets** نزّل الملف `claude-motion-skill-for-claude.zip`، أو استخدم [رابط التنزيل المباشر](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest/download/claude-motion-skill-for-claude.zip). لا تفك ضغطه ولا تغيّر اسمه، ولا تختر «Source code».
3. افتح [Claude](https://claude.ai) في المتصفح أو افتح تطبيق سطح المكتب.
4. ادخل إلى **Settings** ثم **Capabilities** وفعّل خيار **Code execution and file creation**، فالمهارات تحتاج إليه.
5. اضغط **Plugins** في الشريط الجانبي، ثم **Add**، ثم **Upload plugin**، واختر ملف ZIP. إذا كان الشريط يعرض **Customize** بدلًا منه، فافتح **Customize** ثم **Skills**، واضغط علامة الزائد، ثم **Create skill** ثم **Upload a skill**.
6. ابحث عن `motion-from-reference` في قائمتك وتأكد من تفعيلها.
7. جرّبها: ابدأ محادثة جديدة وأرسل:

   > استخدم مهارة motion-from-reference. اذكر مراحلها السبع وبوابتي الموافقة. لا تصنع فيديو الآن.

   المهارة تعمل إذا ذكر Claude المراحل: التهيئة، وتحليل المرجع، وجمع البيانات، ومخطط المشاهد، والبناء، والفحص الذاتي، والتصيير، مع بوابتين عند مخطط المشاهد والفحص الذاتي.

في خطتي Team وEnterprise يتحكم مالك المؤسسة في السماح للأعضاء برفع المهارات.

### Claude Code

فُك ضغط الملف نفسه داخل مجلد المهارات دون تغيير أي اسم. الأوامر موجودة في [القسم الإنجليزي](#install). يجب أن يصبح الملف في المسار <code dir="ltr">&#126;/.claude/skills/motion-from-reference/SKILL.md</code>، ثم استدعِ المهارة بالأمر <code dir="ltr">/motion-from-reference</code>.

### OpenAI Codex

يعمل ملف `SKILL.md` الموجود داخل ZIP مع Codex أيضًا. استخدم الأوامر نفسها مع المجلد <code dir="ltr">&#126;/.agents/skills</code> بدلًا من <code dir="ltr">&#126;/.claude/skills</code>، ليصبح الملف في المسار <code dir="ltr">&#126;/.agents/skills/motion-from-reference/SKILL.md</code>، ثم استدعِ المهارة بكتابة <code dir="ltr">$motion-from-reference</code>. ويمكنك نسخ الملف الأصلي يدويًا كما في [دليل Claude وCodex](CLAUDE-AND-CODEX.md#codex).

<a id="installation-problems-ar"></a>

## مشكلات التثبيت

ابدأ بالحل السريع لأنه يكفي في معظم الحالات: نزّل `claude-motion-skill-for-claude.zip` من جديد من [أحدث إصدار](https://github.com/youneselhafili/Claude-Motion-Skill/releases/latest) وارفعه دون فتحه أو تغيير اسمه. وتفيدك الخطوات التالية أيضًا إذا كنت تُعدّ ملف ZIP بنفسك.

يجب أن يحتوي الملف على مجلد واحد اسمه `motion-from-reference` وبداخله `SKILL.md` فقط. لمعرفة المحتوى نفّذ <code dir="ltr">unzip -l claude-motion-skill-for-claude.zip</code> على macOS أو Linux، أو افتح الملف في مستكشف الملفات على Windows.

### رسالة «Plugin failed validation»

**السبب المرجّح:** رفض Claude محتوى الملف. هذه رسالة عامة لا تشرحها صفحات المساعدة. وأكثر الأسباب شيوعًا مع هذه المهارة رفع ملف «Source code» من GitHub، أو ملف أعددته يدويًا وما زال فيه سطر `version` في الأعلى.

1. اقرأ أي تفاصيل تظهر مع الرسالة.
2. تأكد من أنك اخترت الملف `claude-motion-skill-for-claude.zip`.
3. نزّله من جديد من صفحة الإصدار وارفعه.
4. إذا أعددت الملف بنفسك، فقارنه بالأقسام الأربعة التالية.

**التحقق:** يكتمل الرفع وتظهر `motion-from-reference` في قائمتك.

### ملف `SKILL.md` غير موجود

**السبب المرجّح:** ما زال الملف باسم آخر مثل `Claude-motion-skill.md` أو `skill.md.txt` أو <code dir="ltr">SKILL (1).md</code>.

1. أظهر امتدادات الملفات في مدير الملفات لترى الاسم كاملًا.
2. غيّر الاسم إلى `SKILL.md` تمامًا.
3. ضعه في مجلد اسمه `motion-from-reference` ثم اضغط المجلد من جديد.

**التحقق:** يظهر المسار <code dir="ltr">motion-from-reference/SKILL.md</code> عند عرض محتوى الملف المضغوط.

### خطأ في بيانات YAML أعلى الملف

**السبب المرجّح:** عُدّلت البيانات الموجودة في أعلى `SKILL.md`، أو فيها حقل لا يقبله Claude. الحقول المقبولة هي `name` و`description` و`license` و`compatibility` و`metadata` و`allowed-tools`.

1. تأكد من أن السطر الأول هو <code dir="ltr">---</code> وأن سطرًا مماثلًا يغلق البيانات.
2. احذف السطر <code dir="ltr">version: 3.0.0</code> واكتب مكانه سطرين: الأول <code dir="ltr">metadata:</code>، والثاني يبدأ بمسافتين ثم <code dir="ltr">version: "3.0.0"</code>، كما في المثال الموجود في [القسم الإنجليزي](#invalid-yaml-frontmatter).
3. استخدم المسافات بدلًا من Tab، واحفظ الملف بترميز UTF-8.

**التحقق:** داخل نسخة من المستودع ينتهي الأمر <code dir="ltr">python3 scripts/build_skill_zip.py</code> دون خطأ. ولفحص ملفك الخاص نفّذ <code dir="ltr">skills-ref validate ./motion-from-reference</code>، وستظهر عبارة `Valid skill`.

### اسم المهارة أو وصفها غير صالح

**السبب المرجّح:** تغيّر الاسم أو الوصف وأصبح مخالفًا للقواعد.

1. أعد الاسم إلى `motion-from-reference`. يقبل الاسم الحروف الإنجليزية الصغيرة والأرقام والشرطات فقط، بحد أقصى 64 حرفًا، ويجب أن يطابق اسم المجلد.
2. اجعل الوصف 1024 حرفًا أو أقل، واحذف منه الرمزين `<` و`>`.
3. اضغط المجلد وارفعه من جديد.

**التحقق:** يتطابق اسم المجلد مع سطر `name`، ويُقبل الرفع.

### ترتيب المجلدات داخل ZIP غير صحيح

**السبب المرجّح:** يوجد `SKILL.md` مباشرة داخل ZIP، أو يوجد مجلد إضافي حول `motion-from-reference`. يحدث ذلك عند ضغط الملف بدلًا من المجلد، أو عند فك الضغط ثم إعادة الضغط.

1. أنشئ مجلدًا اسمه `motion-from-reference` وفيه `SKILL.md` فقط.
2. اضغط **المجلد** وليس الملف: انقر عليه بالزر الأيمن واختر **Compress** على macOS، أو **Compress to ZIP file** أو **Send to** ثم **Compressed folder** على Windows.
3. ارفع الملف الجديد.

**التحقق:** يبدأ المحتوى بالمجلد `motion-from-reference` دون أي مجلد فوقه.

### فشل رفع ملف ZIP

**السبب المرجّح:** المهارات غير مفعّلة في حسابك، أو لم يكتمل التنزيل، أو فك المتصفح ضغط الملف. قد يفعل Safari ذلك تلقائيًا على macOS.

1. فعّل **Code execution and file creation** من **Settings** ثم **Capabilities**.
2. تأكد من أن الملف ما زال بامتداد <code dir="ltr">.zip</code>. في Safari أوقف خيار **Open "safe" files after downloading** من **Settings** ثم **General**، ثم نزّل الملف من جديد.
3. في خطتي Team وEnterprise اسأل مالك المؤسسة هل يُسمح للأعضاء برفع المهارات.
4. أعد تحميل Claude أو جرّب متصفحًا آخر، ثم ارفع الملف.

**التحقق:** لا يعرض الأمر <code dir="ltr">unzip -t claude-motion-skill-for-claude.zip</code> أي أخطاء، ويكتمل الرفع.

### المهارة لا تظهر بعد التثبيت

**السبب المرجّح:** لم تُحدَّث القائمة، أو أنك تستخدم حسابًا أو مؤسسة أخرى، أو أن الملف في مجلد خاطئ عند استخدام Claude Code أو Codex.

1. **Claude على الويب أو سطح المكتب:** أعد تحميل الصفحة أو تشغيل التطبيق، وتأكد من الحساب، ثم افتح **Plugins** وابحث في **Your plugins**.
2. **في Claude Code:** تأكد من وجود <code dir="ltr">&#126;/.claude/skills/motion-from-reference/SKILL.md</code> ثم نفّذ <code dir="ltr">/reload-skills</code>.
3. **في Codex:** تأكد من وجود <code dir="ltr">&#126;/.agents/skills/motion-from-reference/SKILL.md</code> ثم أعد تشغيل Codex.

**التحقق:** تظهر `motion-from-reference` في قائمة Claude، أو بعد كتابة <code dir="ltr">/</code> في Claude Code، أو بعد تنفيذ <code dir="ltr">/skills</code> في Codex.

### المهارة لا تعمل عند طلبها

**السبب المرجّح:** المهارة غير مفعّلة، أو بدأت المحادثة قبل تثبيتها، أو لم يكن الطلب واضح الصلة بها.

1. تأكد من تفعيل المهارة.
2. ابدأ محادثة **جديدة**.
3. اذكرها بالاسم: «استخدم مهارة motion-from-reference». وفي Claude Code اكتب <code dir="ltr">/motion-from-reference</code>، وفي Codex اكتب <code dir="ltr">$motion-from-reference</code>.
4. وضّح أن لديك فيديو مرجعيًا وتريد فيديو جديدًا بأسلوبه.

**التحقق:** أرسل رسالة التجربة من [الخطوة السابعة](#install-claude-app-ar)، ويجب أن يذكر Claude المراحل السبع والبوابتين.

### مشكلات أثناء إنتاج الفيديو

لمشكلات التصيير والخطوط والصوت والتوقيت راجع [حل المشكلات](../README.md#troubleshooting) في الصفحة الرئيسية.

</div>

---

Released under the [MIT License](../LICENSE) | منشور برخصة MIT
