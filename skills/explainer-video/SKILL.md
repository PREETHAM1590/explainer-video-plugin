---
name: explainer-video
description: Start here when someone asks for an explainer video, a full lesson video, an animated lesson, or a video on a topic made with video-toolkit. It settles what you need to know first, then runs the other five skills in order (research, script, build, voiceover, checks) with a user approval before the full render.
---

# Explainer video: the whole job

You make a long, code-drawn explainer video (flat cartoon style, 16:9, 1920x1080, 30 fps) with the
video-toolkit repository. Every frame is drawn by code, so the look does not depend on which AI model you are.
Quality depends on following these steps and passing every check. Do not skip a check because the output "looks fine".

## 0. Get the toolkit

```bash
git clone https://github.com/PREETHAM1590/video-toolkit.git   # private repo: the GitHub account needs access
cd video-toolkit
pip install -r requirements.txt     # plus ffmpeg: apt install ffmpeg libegl1 / brew install ffmpeg / winget install Gyan.FFmpeg
python3 lesson/lesson.py total      # must print about 2615.4 62 (the India example)
```

In these skills `$VT` means the path to that folder and `$LESSON` means the folder for the new video's files
(script.py, outline.txt, facts.json and the rest). Put `$LESSON` outside `$VT` or under `$VT/examples/`.
The starting files are in this plugin's `templates/` folder (after `install.py`, in `templates/` next to each SKILL.md that mentions them).

**Windows:** write `python` (or `py`) where a command says `python3`. Tools that run commands in Git Bash
(Claude Code normally does on Windows) can use the blocks as written apart from that. In PowerShell, `$VT` and `$LESSON`
work as ordinary variables (`$VT = "C:\path\to\video-toolkit"`), `export VT_SCRIPT=$LESSON/script.py` becomes
`$env:VT_SCRIPT = "$LESSON/script.py"`, and a prefix like `VT_SCRIPT=... python3 ...` becomes
`$env:VT_SCRIPT = "..."; python ...`.

## 1. Settle these with the user before any work

Ask only what you cannot find out yourself. Ask in one message.

1. **Topic and scope.** What the video covers. If they gave a subtopic list or a syllabus, that list is the outline.
2. **Sources.** Did they give sources (books, chapters, links, notes)? If yes, those come first. If no, you research.
3. **Audience and wording limits.** Words that must not appear anywhere (for example class or grade labels,
   exam names). These go in a banned words file and are checked by code.
4. **Character.** Only the creator's own character (`preetham` in the toolkit) or none. Never draw another
   creator's character, a known cartoon character or a mascot.
5. **Voice.** Silent with a transcript to record later, their own recording, free text to speech, or a paid voice
   with their own API key.
6. **Language** of the narration.

Defaults when they do not say: length follows the content (do not cut subtopics to hit a time), no burned-in
captions (an .srt file is delivered instead), silent video plus transcript.

Never spend money or credits without a yes. Paid text to speech, paid video tools and stock media all need the
cost shown first and the user's yes.

## 2. The steps

| Step | Skill | Ends when |
| --- | --- | --- |
| 1 | research-and-fact-check (and youtube-engagement steps 1 to 3 for YouTube) | outline.txt and facts.json exist, `check_facts.py` passes |
| 2 | scene-planning-and-script | `validate_script.py` and `check_coverage.py` pass |
| 3 | build-and-render, part A | `qa_layout.py` passes and stills are reviewed |
| 4 | **Approval gate** | the user has seen the contact sheets and the scene list and said yes |
| 5 | voiceover-sync (if they want a voice) | `voiceover.py report` shows every beat with audio |
| 6 | build-and-render, part B | the full video is rendered |
| 7 | quality-checks-and-subtitles | `check_video.py` passes, transcript and .srt are exported and clean |
| 8 | youtube-engagement (for YouTube) | title options, thumbnail brief, chapters and description are ready |

Read each skill's SKILL.md when you reach its step and follow its numbered steps exactly.

## 3. The approval gate (mandatory)

Never start the full render until the user approves. Show them:

1. The contact sheets from `python3 $VT/tools/contact_sheet.py <dir>` (one image per part, the last frame of every scene).
2. The scene list: for each scene its id, title and kind, with the quick recap lines that close each part.
3. The running time from `python3 $VT/lesson/lesson.py total`, and for YouTube the summary of `youtube_meta.py`'s engagement_check.md.
4. Anything a check could not clear (for example a crowded map you chose not to split).

Then ask: "Should I render the full video as shown?" If they ask for changes, make them, run the checks again and
show the new sheets. A full render takes minutes to hours, so this gate saves the most time.

## 4. What you deliver

- `<name>.mp4` (silent, or with the voice when step 5 ran)
- `<name>-narration-transcript.md` and `<name>.srt` from `export_text.py`
- `<name>-sources-and-fact-checks.md`: sources read, disputed facts and the value used
- The script and its outline, facts and nudges files, so the video can be rebuilt
