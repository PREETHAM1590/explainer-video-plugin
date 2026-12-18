---
name: build-and-render
description: Use when rendering stills or the full video of a video-toolkit lesson, fixing layout problems such as overlapping or cut-off labels, reviewing frames, making contact sheets for the user's approval, or rendering the final mp4.
---

# Build and render

Part A makes every screen clean and gets the user's approval. Part B renders the full video.
Set the script once for every command:

```bash
export VT_SCRIPT=$LESSON/script.py
```

**Windows:** write `python` (or `py`) where a command says `python3`. Tools that run commands in Git Bash
(Claude Code normally does on Windows) can use the blocks as written apart from that. In PowerShell, `$VT` and `$LESSON`
work as ordinary variables (`$VT = "C:\path\to\video-toolkit"`), `export VT_SCRIPT=$LESSON/script.py` becomes
`$env:VT_SCRIPT = "$LESSON/script.py"`, and a prefix like `VT_SCRIPT=... python3 ...` becomes
`$env:VT_SCRIPT = "..."; python ...`.

## Part A: check every screen

1. **Code layout check (every model does this).**
   ```bash
   python3 $VT/tools/qa_layout.py --fix
   ```
   It draws the last frame of every beat, measures every label and reports overlaps, text off the frame, text cut off
   by its panel and missing glyphs, with red boxes in the saved stills. `--fix` moves map labels to clear spots and
   saves the moves in `nudges.json` next to the script. Run it until it prints `LAYOUT PASS`.
   If problems stay on one scene after `--fix`, the screen holds too much: split the scene in the script
   (scene-planning-and-script skill), then run the check again.
2. **Look at the stills, if you can read images.**
   ```bash
   python3 $VT/lesson/lesson.py stills <scene id> [<scene id> ...]
   ```
   Open the PNG files (the command prints the folder: `ls_<name of $LESSON's folder>` in your temp folder) and check each one against this list:
   - one idea per screen; nothing competes with the newest change;
   - no label touches or covers another label, an arrow or a card edge;
   - every label is readable: dark ink on a light fill, nothing smaller than about 22 px;
   - diagrams read left to right or top to bottom, and arrows point the right way;
   - the character never covers content;
   - maps and diagrams fill the full width, with no progress bar, part tabs or side panel;
   - map regions are real outlines, each in its own colour, with relief marks for hills; never an oval or a blob;
   - each part ends with its quick recap, and every recap line fits on two lines.
   Write down each fault with the scene id and beat, fix it in the script (shorter text, fewer items, split the
   scene, or a nudge), and check again.
   **If you cannot read images**, say so to the user, rely on the code checks in step 1 and `validate_script.py`,
   and make sure the approval gate below happens, because the user's eyes are the visual check.
3. **Contact sheets for the approval gate.**
   ```bash
   python3 $VT/tools/contact_sheet.py $LESSON/review
   ```
   One PNG per part with the last frame of each scene. Add `--beats` for one tile per beat.
4. **Approval gate (mandatory).** Show the user the contact sheets, the scene list (id, title, kind), the
   running time from `lesson.py total`, and anything a check could not clear. Ask "Should I render the full video
   as shown?" Render only after a yes. If they ask for changes, make them, rerun steps 1 to 3 and show the sheets again.

## Part B: render

1. If there will be a voice, run the voiceover-sync skill first, because it changes the timing.
2. Render:
   ```bash
   python3 $VT/tools/render_all.py $LESSON/<name>.mp4          # up to 8 CPU cores, any OS
   ```
   The video encoder is picked automatically (a hardware one if the machine has it, else libx264). To force software
   encoding set `VT_ENCODER=libx264`; `VT_X264_PRESET` and `VT_X264_CRF` tune it.
   On a 4 core machine expect roughly one minute of render time for each three minutes of video.
   For a quick test of one stretch: `python3 $VT/lesson/lesson.py render 30 60 test.mp4`.
3. Run `python3 $VT/tools/check_video.py $LESSON/<name>.mp4 --grid $LESSON/review/grid.png` and look at the grid
   if you can read images.
4. Go on to quality-checks-and-subtitles.

## Rules

- Do not edit `$VT/src` or `$VT/lesson` drawing code to fix one video. Fix the script data, or nudges.
- Do not burn captions into the video.
- Keep render output out of git (the toolkit's .gitignore already skips mp4 and wav).
