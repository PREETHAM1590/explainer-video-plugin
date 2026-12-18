---
name: research-and-fact-check
description: Use when researching the content of an explainer video or lesson, building its subtopic outline, or checking its facts, numbers, names and dates against sources. Works from the user's own sources when they give them, or does the research. Produces outline.txt, facts.json and a sources note.
---

# Research and fact check

Goal: a complete outline of what the video must cover, and every fact in it checked against two sources.
Write files, not just notes in chat, because the later steps check them with code.

## Inputs

- The topic, and the user's sources or subtopic list if they gave one.
- `$LESSON`, the folder for this video's files. Copy the templates from this plugin's `templates/` folder.

## Steps

1. **Collect the full scope.**
   - If the user gave sources, read those first, the full chapters or pages, not summaries.
   - If not, find the main standard sources for the topic (official textbooks, government or standards bodies,
     the original organisation's own pages, a reputable encyclopedia). Read the pages themselves.
   - If a source page cannot be opened, say so in the sources note and use another source. Do not rely on search
     snippets alone.
2. **Write `$LESSON/outline.txt`**, one subtopic per line, with keywords that must appear if it is covered:
   ```
   Monsoon mechanism: monsoon, jet stream, low pressure
   ```
   Cover every subtopic in the sources. Length follows the content: do not drop subtopics to make the video shorter.
3. **Write `$LESSON/facts.json`** (format in `templates/facts.json`). For every number, date, name or ranking that
   will appear in the video:
   - give the value exactly as it will be written in the script, in `numbers`;
   - give at least two sources that agree, or mark it `disputed` with a `note` saying which value you used and why;
   - prefer the user's source when sources differ, and mention the newer value in the note.
4. **Leave out what you cannot confirm**, or soften it ("one of the largest" instead of "the largest").
5. **Write the sources note** `$LESSON/<name>-sources-and-fact-checks.md`: every source read, then each disputed fact
   with both values and the one used.
6. **Run the check** (after the script exists, run it again):
   ```bash
   python3 $VT/tools/check_facts.py $LESSON/facts.json $LESSON/script.py
   ```
   It must print `FACTS PASS`. Every `UNCHECKED number` line is a number in the script with no fact behind it:
   add the fact with its sources, or remove the number from the script.

**Windows:** write `python` (or `py`) where a command says `python3`. Tools that run commands in Git Bash
(Claude Code normally does on Windows) can use the blocks as written apart from that. In PowerShell, `$VT` and `$LESSON`
work as ordinary variables (`$VT = "C:\path\to\video-toolkit"`), `export VT_SCRIPT=$LESSON/script.py` becomes
`$env:VT_SCRIPT = "$LESSON/script.py"`, and a prefix like `VT_SCRIPT=... python3 ...` becomes
`$env:VT_SCRIPT = "..."; python ...`.

## Rules

- Never invent a source, a URL or a quote. If you are not sure a page says something, open it again.
- Two sources means two independent places, not two copies of the same text. `check_facts.py` fails a fact whose sources are the same URL, or that has fewer than two.
- Keep wording limits from the user (for example no class or exam names) out of the outline and facts too.
- If you cannot browse the web, tell the user and ask for their sources instead of filling gaps from memory.
