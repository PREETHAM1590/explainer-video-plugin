---
name: quality-checks-and-subtitles
description: Use before delivering a video-toolkit video, or when the user asks for its transcript, narration script or .srt subtitles. Runs the final checks on the script, the layout, the facts and the rendered file, and exports a clean transcript and .srt.
---

# Quality checks and subtitles

Run all of these on the final script and video. Report each result to the user in one line. Fix and rerun
until every check passes, or tell the user exactly which check still fails and why.

```bash
export VT_SCRIPT=$LESSON/script.py
python3 $VT/tools/validate_script.py $LESSON/script.py --banned $LESSON/banned-words.txt   # SCRIPT PASS
python3 $VT/tools/check_coverage.py  $LESSON/outline.txt                                    # COVERAGE PASS
python3 $VT/tools/check_facts.py     $LESSON/facts.json                                     # FACTS PASS, no UNCHECKED numbers
python3 $VT/tools/qa_layout.py                                                              # LAYOUT PASS
python3 $VT/tools/check_video.py     $LESSON/<name>.mp4 --grid $LESSON/review/grid.png      # VIDEO PASS (add --audio with a voice)
python3 $VT/tools/export_text.py     $LESSON/<name>-narration-transcript.md $LESSON/<name>.srt
```

## Text checks after export

1. Search both exported files for every banned word (case does not matter):
   ```bash
   grep -i -w -f $LESSON/banned-words.txt $LESSON/<name>-narration-transcript.md $LESSON/<name>.srt
   ```
   It must print nothing. `validate_script.py --banned` already checks the script itself, narration and on-screen
   text (titles, chips, cards, quiz and recap), so this grep is the last check on what was actually exported.
2. The transcript's total running time must match `check_video.py`'s duration.
3. Read the first and last 20 cues of the .srt: no cue over two lines, no cue shorter than half a second.

## The transcript and .srt

- The transcript has a heading per part, a sub-heading per scene with its start time, and `**[mm:ss]**` plus the
  narration for each beat. It is the script to record from.
- The .srt splits each beat into cues of at most 84 characters, two lines each. With a voiceover the cue times come
  from the real speech; without one, the beat's time is shared out by word count.
- Do not burn captions into the video; the user uploads the .srt.

## Delivery message

Give the user: the video file, the transcript, the .srt, the sources note, the running time, and any check that did
not pass with the reason.
