# Installation

[Back to README](../README.md) · [Usage](USAGE.md) · [Architecture](ARCHITECTURE.md) · [Examples](EXAMPLES.md)

<div dir="rtl">

**ملخص بالعربية:** التثبيت خطوتان منفصلتان. الأولى إضافة المهارة إلى Claude: انسخ `Claude-motion-skill.md` إلى المجلد `motion-from-reference` باسم `SKILL.md`. والثانية تثبيت أدوات الإنتاج: FFmpeg وPlaywright وChromium، وأضف Whisper إذا احتجت إلى تفريغ الصوت. عند الرفع إلى تطبيق Claude استخدم نسخة دون سطر `version`.

</div>

Installation has two separate parts: adding the skill to Claude, and installing the tools that produce video. The first does not do the second.

## 1. Get the files

```bash
git clone https://github.com/youneselhafili/Claude-Motion-Skill.git
cd Claude-Motion-Skill
```

Without Git, open the repository page, choose **Code**, then **Download ZIP**, and extract it.

## 2. Add the skill to Claude

<a id="claude-code"></a>

### Claude Code

Choose where the skill should be available:

| Scope | Destination |
|---|---|
| All your projects | `~/.claude/skills/motion-from-reference/SKILL.md` |
| One project | `.claude/skills/motion-from-reference/SKILL.md` inside that project |

macOS or Linux, for all projects:

```bash
mkdir -p ~/.claude/skills/motion-from-reference
cp Claude-motion-skill.md ~/.claude/skills/motion-from-reference/SKILL.md
```

Windows PowerShell, for all projects:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills\motion-from-reference"
Copy-Item Claude-motion-skill.md "$HOME\.claude\skills\motion-from-reference\SKILL.md"
```

The file must be named exactly `SKILL.md`. In Claude Code, type `/` and look for `motion-from-reference`. If it is missing, run `/reload-skills`.

Reference: [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

<a id="claude-app"></a>

### Claude on the web or desktop

The app accepts a ZIP that contains the skill folder. Its validator rejects the top-level `version` field, which Claude Code ignores. Build a copy without that one line; the original file stays as it is.

macOS or Linux:

```bash
mkdir -p build/motion-from-reference
sed '/^version: /d' Claude-motion-skill.md > build/motion-from-reference/SKILL.md
(cd build && zip -r motion-from-reference.zip motion-from-reference)
```

Windows PowerShell 7:

```powershell
New-Item -ItemType Directory -Force build\motion-from-reference
Get-Content Claude-motion-skill.md | Where-Object { $_ -notmatch '^version: ' } | Set-Content build\motion-from-reference\SKILL.md
Compress-Archive -Force build\motion-from-reference build\motion-from-reference.zip
```

Then, in Claude:

1. Turn on code execution and file creation.
2. Open **Plugins**, choose **Add**, then **Upload plugin**, and select the ZIP. If your sidebar shows **Customize**, open **Skills** there and choose **Upload a skill**.
3. Make sure the skill is turned on.

Organization settings may limit uploads. Reference: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

> [!NOTE]
> Uploading makes the instructions available. It does not guarantee that the app's environment has Chromium, FFmpeg or Whisper. For full rendering, Claude Code on your own computer gives you the most control.

## 3. Install the production tools

### Required

**FFmpeg** (which includes `ffprobe`):

| System | Command |
|---|---|
| macOS with Homebrew | `brew install ffmpeg` |
| Debian or Ubuntu | `sudo apt install ffmpeg` |
| Windows with winget | `winget install Gyan.FFmpeg` |

**Playwright and Chromium.** Use Node.js or Python; you do not need both for rendering.

With Node.js, inside the video project folder:

```bash
npm install playwright
npx playwright install chromium
```

With Python, inside a virtual environment:

```bash
python -m pip install playwright
python -m playwright install chromium
```

On Linux, `npx playwright install --with-deps chromium` also installs the system libraries.

**Fonts.** Install the typefaces you want to use. For Arabic, confirm that the font contains Arabic letters.

### Optional: transcription

Install Whisper only if the reference has speech to analyse, or if your own voice-over needs word timings. `faster-whisper` needs Python 3.9 or later:

```bash
python -m pip install faster-whisper
```

`openai-whisper` is the other choice named by the skill. On Windows, set this first to avoid a console encoding crash:

```powershell
$env:PYTHONUTF8 = "1"
```

## 4. Check the setup

```bash
ffmpeg -version
ffprobe -version
npx playwright --version       # if you use Node.js
python -m playwright --version # if you use Python
```

Each command you need should print a version. Continue with [Usage](USAGE.md).

## Update or remove

To update, run `git pull` and copy the file again. To remove the skill from Claude Code, delete the `motion-from-reference` folder. In the app, remove it from your skills list.

---

Released under the [MIT License](../LICENSE) | منشور برخصة MIT
