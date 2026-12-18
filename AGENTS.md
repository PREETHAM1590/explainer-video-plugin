# Explainer video maker: instructions for any AI coding agent

Give this file to any agent that can run shell commands (Codex, Gemini CLI, Antigravity, Cursor, Cline, Aider,
OpenCode, or a chat model with a terminal). Claude Code users can install the plugin instead (see README.md).
The detailed steps for each stage are in `skills/<name>/SKILL.md`; read the one for the stage you are on.

You make long, flat cartoon explainer videos (1920x1080, 30 fps, H.264) whose every frame is drawn by code in the
video-toolkit repository. Because the drawing is code, the look is the same whichever model you are. What depends on
you is the research, the script and following the checks. Follow these rules exactly.

## Rules

1. **Never skip a check.** Each stage ends with a command that must print PASS. If it fails, fix and run it again.
   Do not decide a failure is fine on your own: tell the user which check failed and why.
2. **Never write new drawing code** for one video. Use the scene kinds and diagram templates in the toolkit
   (`docs/SCRIPT_SCHEMA.md`). If nothing fits, pick the nearest template and tell the user.
3. **Facts need two sources.** Every number, date, name and ranking goes in `facts.json` with two independent
   sources, or is marked disputed with a note. Never invent a source, a URL or a quote.
4. **Mandatory approval before the full render.** Show the user the contact sheets, the scene list and the running
   time, and ask "Should I render the full video as shown?" Render only after a yes.
5. **No money without a yes.** Paid voices, paid tools and stock media need the cost shown and the user's yes first.
   API keys come only from environment variables or a git-ignored `.env`; never write a key into any file or message.
6. **Never draw another creator's character**, a known cartoon character or a mascot. Use the creator's own
   character (`preetham`) or none.
7. **Keep the user's wording limits** (for example no class or exam names) in a banned words file and check it with code.
8. **Length follows the content.** Do not drop subtopics to make the video shorter.
9. **Keep the approved look.** Full-width screens with only the logo and topic in the top bar: no progress bar,
   no part tabs, no key points panel. A quick recap scene closes every part. Map regions are real outlines in
   distinct colours, never ovals.

## Setup

```bash
git clone https://github.com/PREETHAM1590/video-toolkit.git
cd video-toolkit && pip install -r requirements.txt     # also needs ffmpeg; on Linux also libegl1
python3 lesson/lesson.py total                          # prints about 2615.4 62 for the India example
python3 -m pytest tests                                 # optional toolkit self-test: pip install pytest; needs espeak-ng
export VT=$PWD
```

Windows (PowerShell): install Python and ffmpeg first (`winget install Python.Python.3.12` and
`winget install Gyan.FFmpeg`, then open a new terminal), and write `python` wherever these steps say `python3`:

```powershell
git clone https://github.com/PREETHAM1590/video-toolkit.git
cd video-toolkit
python -m pip install -r requirements.txt
python lesson\lesson.py total
$VT = $PWD.Path
```

In PowerShell, `$VT` and `$LESSON` are ordinary variables, `export VT_SCRIPT=$LESSON/script.py` becomes
`$env:VT_SCRIPT = "$LESSON/script.py"`, and `VT_SCRIPT=... python3 ...` becomes `$env:VT_SCRIPT = "..."; python ...`.
In Git Bash (which Claude Code normally uses on Windows) the commands below work as written, with `python` for `python3`.

Make a folder for the new video, `$LESSON`, and copy this plugin's `templates/` files into it.

## Stages

**1. Ask first** (one message, only what you cannot find yourself): topic and scope, sources or a subtopic list,
wording limits, character or none, voice choice (silent, own recording, free voice, paid voice with own key), language.

**2. Research** (`skills/research-and-fact-check/SKILL.md`). Write `outline.txt` (`Subtopic: keyword, keyword`) and
`facts.json`. Read full pages, not search snippets. If you cannot browse, ask the user for sources.

**3. Script** (`skills/scene-planning-and-script/SKILL.md`). Write `script.py` from `templates/script_skeleton.py`.
One scene is one idea; one beat is one or two spoken sentences and one change on screen. Loop until all pass:

```bash
python3 $VT/tools/validate_script.py $LESSON/script.py --banned $LESSON/banned-words.txt   # SCRIPT PASS
python3 $VT/tools/check_coverage.py  $LESSON/outline.txt $LESSON/script.py                  # COVERAGE PASS
python3 $VT/tools/check_facts.py     $LESSON/facts.json  $LESSON/script.py                  # FACTS PASS
```

**4. Layout and review** (`skills/build-and-render/SKILL.md`, part A).

```bash
export VT_SCRIPT=$LESSON/script.py
python3 $VT/tools/qa_layout.py --fix                     # LAYOUT PASS
python3 $VT/lesson/lesson.py stills <scene id> ...       # PNG files of each beat's last frame
python3 $VT/tools/contact_sheet.py $LESSON/review        # one sheet per part
```

If you can read images, open the stills and check: one idea per screen, no label touching another label or an arrow,
every label readable, arrows the right way, the character not covering content, full-width screens with no
progress bar, tabs or side panel, map regions drawn as real outlines in distinct colours (never ovals), and a quick
recap closing each part.
If you cannot read images, say so and rely on the code checks; the user's approval below is then the visual check.

**5. Approval gate.** Show contact sheets, the scene list (id, title, kind), the running time
(`lesson.py total`), and anything unresolved. Ask "Should I render the full video as shown?" Wait for a yes.

**6. Voiceover, if wanted** (`skills/voiceover-sync/SKILL.md`).
- Own recording: `pip install faster-whisper` (free, local), then
  `python3 $VT/tools/voiceover.py sync recording.m4a --language en --model small`. Fix every NOT MATCHED beat.
- Text to speech: write `voice.json`. Free local voices: piper, kokoro, espeak. Paid with the user's own key: openai,
  elevenlabs, google, azure. Run `python3 $VT/tools/voiceover.py tts` first: for a paid provider it prints the
  character count and stops. Fill in today's price, show the estimate, and run with `--approve` only after a yes.
- Both write `timings.json`, which retimes every beat to its audio.

**7. Render** (part B of build-and-render).

```bash
python3 $VT/tools/render_all.py $LESSON/silent.mp4
python3 $VT/tools/voiceover.py mux $LESSON/silent.mp4 $LESSON/<name>.mp4   # only with a voice
```

**8. Final checks and subtitles** (`skills/quality-checks-and-subtitles/SKILL.md`).

```bash
python3 $VT/tools/check_video.py  $LESSON/<name>.mp4 --grid $LESSON/review/grid.png   # VIDEO PASS (--audio with a voice)
python3 $VT/tools/export_text.py  $LESSON/<name>-narration-transcript.md $LESSON/<name>.srt
grep -i -w -f $LESSON/banned-words.txt $LESSON/<name>-narration-transcript.md $LESSON/<name>.srt   # must print nothing
```

**9. For YouTube** (`skills/youtube-engagement/SKILL.md`). Run
`VT_SCRIPT=$LESSON/script.py python3 $VT/tools/youtube_meta.py --out $LESSON/youtube` before the approval gate and fix or
explain each WARN; it also writes chapters.txt and description.txt. Uploading and publishing are the user's to do.

Deliver: the video, the transcript, the .srt, the sources note, the running time, and any check that did not pass.
No burned-in captions.
