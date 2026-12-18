---
name: scene-planning-and-script
description: Use when turning a researched outline into the scenes, beats and spoken narration of an explainer video for video-toolkit, or when editing an existing lesson script. Produces script.py that passes validate_script.py and check_coverage.py.
---

# Scene planning and script writing

Goal: `$LESSON/script.py` in the toolkit's format (see `$VT/docs/SCRIPT_SCHEMA.md`), covering the whole outline,
with no crowded screens. Start from `templates/script_skeleton.py` in this plugin.

## Structure

1. Title scene, then for each part: a chapter card, then 4 to 15 scenes, then a quiz (4 to 8 questions) and a recap.
   (The India example also opens with a 16 second animated hook; that scene is specific to India.)
2. Set `TOPIC`: logo word, subtitle, tagline, `character` (the creator's own, or None), parts with one colour each.
3. One scene = one idea. One beat = one or two spoken sentences = one change on screen.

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
| a place (India only for now) | `map` |

Never write new drawing code to make a scene. If no template fits, pick the nearest template and say so to the user.
Vary the kinds: two scenes in a row with the same kind and the same look is a sign to rethink one of them.

## Writing beats

1. `say`: what is on screen. `nar`: what the narrator says, in spoken style.
2. Short spoken sentences, 25 words at most; a beat 32 words at most. Talk to the viewer ("you"), ask a question
   now and then, give a memory hook where one exists.
3. On screen only short words: tags, notes of at most 52 characters, card lines. Full sentences live only in the narration.
4. `note`: one KEY POINTS line per beat on map and diagram scenes, where the words before the first colon become the bold lead, like `Bhabar: pebbly belt`.
5. Every number, name and date must be in `facts.json` exactly as written.
6. Keep the user's wording limits: put the words in a banned file (see `templates/banned-words.txt`).

## Limits (the validator enforces them)

At most 9 beats and 8 notes on one screen, 6 cards, 5 chapter items, 6 recap items, 4 quiz options, and the item
limits of each template (timeline 7, cycle 6, flow 6, layers 6, tree 5, labelled 6). Over a limit: split the scene
at the point the validator suggests, and give the second half its own title.

## Check loop (repeat until both pass)

```bash
python3 $VT/tools/validate_script.py $LESSON/script.py --banned $LESSON/banned-words.txt
python3 $VT/tools/check_coverage.py $LESSON/outline.txt $LESSON/script.py
VT_SCRIPT=$LESSON/script.py python3 $VT/lesson/lesson.py total
```

`validate_script.py` must print `SCRIPT PASS` (fix WARN lines too unless there is a reason), `check_coverage.py`
must print `COVERAGE PASS`. Then run `check_facts.py` from the research skill again.
