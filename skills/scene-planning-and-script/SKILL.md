---
name: scene-planning-and-script
description: Use when turning a researched outline into the scenes, beats and spoken narration of an explainer video for video-toolkit, or when editing an existing lesson script. Produces script.py that passes validate_script.py and check_coverage.py.
---

# Scene planning and script writing

Goal: `$LESSON/script.py` in the toolkit's format (see `$VT/docs/SCRIPT_SCHEMA.md`), covering the whole outline,
with no crowded screens. Start from `templates/script_skeleton.py` in this plugin.

## Structure

1. Title scene, then for each part: a chapter card, 4 to 15 scenes, and a **quick recap** (`kind='partrecap'`)
   that reveals the part's key points one short line at a time. Then a quiz (4 to 8 questions) and a final recap.
   (The India example also opens with a 16 second animated hook; that scene is specific to India.)
2. The screen has no progress bar, no part tabs and no key points panel: the top bar shows only the logo and the
   topic, and every map and diagram uses the full width. Don't add any of these back.
3. Set `TOPIC`: logo word, subtitle, tagline, `character` (the creator's own, or None), parts with one colour each.
4. One scene = one idea. One beat = one or two spoken sentences = one change on screen.

## Choosing a scene kind

| The idea is... | Use |
| --- | --- |
| a sequence of steps or a process | diagram `flow` |
| dates in order | diagram `timeline` |
| a loop (water cycle, feedback) | diagram `cycle` |
| a stack (layers, levels, hierarchy) | diagram `layers` |
| one thing splitting into kinds | diagram `tree` |
| parts of one object | diagram `labelled` |
| 3 to 6 things side by side | `cards` |
| two things compared point by point | `compare` |
| a place (India only for now) | `map`. Regions are real outlines in distinct colours, never ovals |
| how a landmass formed or moved (India only for now) | `plates`: Gondwana, the drift, the collision, the Himalayas rising, today's neighbours; every beat sets `ma` |
| the end of a part | `partrecap`: `sub`, `items` (short lines), one beat per item with `show` |

Never write new drawing code to make a scene. If no template fits, pick the nearest template and say so to the user.
Vary the kinds: two scenes in a row with the same kind and the same look is a sign to rethink one of them.

## Writing beats

1. `say`: what is on screen. `nar`: what the narrator says, in spoken style.
2. Short spoken sentences, 25 words at most; a beat 32 words at most. Talk to the viewer ("you"), ask a question
   now and then, give a memory hook where one exists.
3. On screen only short words: tags, card lines, recap lines. Full sentences live only in the narration.
4. `note` (optional): a short revision point of at most 52 characters, like `Bhabar: pebbly belt`. It is not drawn;
   collect a part's notes and turn the most important ones into that part's quick recap lines (under 72 characters each).
5. Every number, name and date must be in `facts.json` exactly as written.
6. Keep the user's wording limits: put the words in a banned file (see `templates/banned-words.txt`).

## Limits (the validator enforces them)

At most 9 beats on one screen, 6 cards of at most 5 lines, 5 chapter items, 6 final recap items, 10 quick recap items, exactly 4 quiz options (and 2 beats per quiz), a `row` beat in every `compare`, and the item
limits of each template (timeline 7, cycle 6, flow 6, layers 6, tree 5, labelled 6). Over a limit: split the scene
at the point the validator suggests, and give the second half its own title.

## Check loop (repeat until both pass)

```bash
python3 $VT/tools/validate_script.py $LESSON/script.py --banned $LESSON/banned-words.txt
python3 $VT/tools/check_coverage.py $LESSON/outline.txt $LESSON/script.py
VT_SCRIPT=$LESSON/script.py python3 $VT/lesson/lesson.py total
```

**Windows:** write `python` (or `py`) where a command says `python3`. Tools that run commands in Git Bash
(Claude Code normally does on Windows) can use the blocks as written apart from that. In PowerShell, `$VT` and `$LESSON`
work as ordinary variables (`$VT = "C:\path\to\video-toolkit"`), `export VT_SCRIPT=$LESSON/script.py` becomes
`$env:VT_SCRIPT = "$LESSON/script.py"`, and a prefix like `VT_SCRIPT=... python3 ...` becomes
`$env:VT_SCRIPT = "..."; python ...`.

`validate_script.py` must print `SCRIPT PASS` (fix WARN lines too unless there is a reason), `check_coverage.py`
must print `COVERAGE PASS`. Then run `check_facts.py` from the research skill again.
