---
name: youtube-engagement
description: Use when planning, scripting, reviewing or packaging a code-built explainer video for YouTube, when choosing a title, thumbnail, hook, chapters or description, or when a lesson script needs a retention and pacing check before render or upload.
---

# YouTube engagement for code-built explainers

Plain steps any model can follow (Claude, ChatGPT, DeepSeek, GLM, Gemini). No special tools are needed: only reading files, editing the lesson's `script.py`, and running Python. `$VT` is the video-toolkit folder.

**Core idea:** YouTube recommends a video when viewers click it, keep watching, and are glad they watched. So the title and thumbnail make one promise, the first 30 seconds start keeping it, and the rest is short, clear segments with questions along the way.

## When to run which step

| Stage | Steps |
|---|---|
| Before writing the script | 1, 2, 3 |
| While writing scenes and beats | 4, 5, 6 |
| After the script validates, before the full render | 7 (must pass or be explained) |
| Before upload | 8, 9, 10 |

## Step 1. Write the promise

Write one sentence: "After this video you can ___." Then write the one question the video answers, in the words a viewer would type into search. Every later step must serve this promise.

## Step 2. Title (write 3, pick 1)

Each title:
- under 60 characters, the topic words first (what people search for);
- names the question or the payoff, and the video really delivers it in the first 30 s;
- no labels for school classes, grades or exams anywhere;
- same pattern across a series, e.g. `India's Rivers: Why the Ganga never dries up`.
Keep the other two for YouTube's "Test & compare" (it picks the winner by watch time).

## Step 3. Thumbnail brief

Fill in this brief (the toolkit has no thumbnail tool; `python3 $VT/lesson/lesson.py at <seconds> thumb.png` saves any frame as a start):
- **Frame:** 1920 x 1080 minimum, 3840 x 2160 preferred, 16:9.
- **Words:** 2 to 4 big words that add to the title, not repeat it.
- **Focus:** one picture: the map or diagram that answers the question, plus the presenter character with a clear expression.
- **Contrast:** bright subject on a plain background, part colour as accent.
- **Check:** shrink to 320 x 180; the words must still read.
- **Honesty:** show only what the video shows.

## Step 4. Hook: the first 10 to 20 seconds

Make the first scene a short hook, before the title card (the India example has a `hook` scene; for other topics use a `diagram` or `cards` scene with these three beats):
1. Ask the title's question, with a striking visual (map zoom, number, before/after).
2. Say why it matters to the viewer in one line.
3. Say what they will know by the end ("By the end, you'll be able to...").
No greetings, channel intro or agenda before this. The title card and agenda come after.

## Step 5. Structure: segments with signposts

- Split the lesson into parts of 6 to 10 minutes; each part starts with a `chapter` scene and can stand alone.
- Inside a part, change the scene kind (map, diagram, cards, compare) at least every 60 to 90 s.
- Every part has at least one **pause-and-think** beat: ask a question on screen, hold 4 to 5 s, then answer. The final quiz is extra, not a replacement.
- End each part with a quick recap scene (`partrecap`) that reveals its key points one line at a time.
- The last 20 s are a recap or "next video" screen with no new content, so end screens can cover it.

## Step 6. Each scene and beat

- One idea per screen, using the full width. Short labels, the key word in the accent colour (signalling). No progress bar, part tabs or side panel.
- Remove decoration that does not explain anything: extra icons, busy backgrounds, music under speech.
- Narration in a "you and I" voice: "Look at the map. See how the rivers..."; short sentences; 130 to 160 spoken words per minute; no beat over 32 words (the validator's limit).
- Words and visuals together: when the narration names a place or part, that place or part is highlighted at that moment.
- Bring in the presenter character only at key moments (hook, part starts, questions), not on every screen.
- Before explaining a process, show the whole picture once, then zoom into steps.

## Step 7. Retention check (run before the full render)

```
VT_SCRIPT=$LESSON/script.py python3 $VT/tools/youtube_meta.py --out $LESSON/youtube
```
On Windows write `python` for `python3`; in PowerShell this line is
`$env:VT_SCRIPT = "$LESSON/script.py"; python $VT/tools/youtube_meta.py --out $LESSON/youtube`.

Read `engagement_check.md`. Fix every WARN in the script, or write one line in the plan saying why it stays. The checks are:
- video opens on a hook of 30 s or less;
- no stretch longer than 6 minutes without a question for the viewer;
- no run of the same scene kind longer than 90 s;
- narration pace between 110 and 185 words per minute, no beat over 45 words;
- each part under about 12 minutes;
- last scene at least 20 s and free of new content;
- chapters valid (first at 00:00, at least 3, each at least 10 s, ascending).

## Step 8. Chapters and description

The same script writes `chapters.txt` and `description.txt`. Use `--level scenes` for finer chapters on long lessons. Then fill the description:
1. First two lines: the question and the payoff, with the search words (these show before "more").
2. Chapters list (paste `chapters.txt`).
3. One line that captions are available.
4. Links: the series playlist and the next video.
Keep the video's own text free of class, grade and exam labels.

## Step 9. Captions, audio and languages

- Upload the `.srt` from `$VT/tools/export_text.py` as English subtitles. Do not burn captions into the picture.
- A silent video cannot be auto-dubbed. Add a voiceover with the voiceover-sync skill, then turn on auto dubbing (Hindi, Tamil, Telugu, Malayalam, Bengali and more) or add your own audio tracks. Translate the title and description too.

## Step 10. Upload and learn

Uploading and publishing are the user's to do. Hand them the files and this list; never upload or publish for them.

- Upload unlisted first, check playback, chapters and captions, then publish. Any time of day is fine.
- Add to the series playlist; set an end screen to the next part.
- Run "Test & compare" with the three titles or thumbnails.
- After 48 hours and again after 2 weeks, open the retention report: note the intro % at 30 s, the dips (where people skip) and spikes (rewatching). Write one lesson learned per video into the project notes and apply it to the next script.
- Cut 2 or 3 Shorts (9:16, under 60 s) from strong single scenes, each pointing to the full video.

## Final checklist

- [ ] Promise sentence and search question written
- [ ] 3 titles written, one picked, no class or exam labels
- [ ] Thumbnail brief filled, readable at 320 x 180
- [ ] First scene is a hook of 30 s or less that matches the title
- [ ] Parts of 6 to 10 min, each starting with a chapter scene
- [ ] A pause-and-think question in every part
- [ ] Scene kind changes at least every 90 s
- [ ] Narration conversational, 130 to 160 words per minute
- [ ] No decoration that doesn't explain
- [ ] `youtube_meta.py` run, every WARN fixed or explained
- [ ] Last 20 s free for end screen
- [ ] chapters.txt and description.txt filled in
- [ ] .srt uploaded; voiceover planned for dubbing
- [ ] Playlist, end screen, Test & compare set
- [ ] Retention lessons written down after publishing

## Common mistakes

| Mistake | Fix |
|---|---|
| Greeting and agenda before the question | Move the hook first; greet after it, briefly |
| Only a quiz at the end of a 30+ min video | One question per part |
| Clickbait title the video doesn't answer early | Answer starts inside 30 s; YouTube ranks by watch time |
| Long single map scene | Split into map, diagram, compare |
| Thinking captions or upload time boost ranking | They don't; captions help learning, timing doesn't matter |
