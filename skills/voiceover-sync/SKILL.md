---
name: voiceover-sync
description: Use when the user uploads their own narration recording for a video-toolkit lesson, wants a voice made with text to speech (free local voices or a paid provider with their own API key), or wants the video's scenes retimed and synced to audio. Transcribes with free local speech to text, matches the words to each beat, retimes, adds the audio and rebuilds the subtitles.
---

# Voiceover sync

Every beat is retimed so its visuals start the moment its sentence is spoken. All commands use the script in
`VT_SCRIPT` and write next to it: `timings.json` (beat timings) and `voiceover/` (clips, words, track).

```bash
export VT_SCRIPT=$LESSON/script.py
```

**Windows:** write `python` (or `py`) where a command says `python3`. Tools that run commands in Git Bash
(Claude Code normally does on Windows) can use the blocks as written apart from that. In PowerShell, `$VT` and `$LESSON`
work as ordinary variables (`$VT = "C:\path\to\video-toolkit"`), `export VT_SCRIPT=$LESSON/script.py` becomes
`$env:VT_SCRIPT = "$LESSON/script.py"`, and a prefix like `VT_SCRIPT=... python3 ...` becomes
`$env:VT_SCRIPT = "..."; python ...`.

## Path A: the user's own recording

1. Ask them to read the transcript (`export_text.py` output) in order. Pauses, small ad-libs and a skipped line are fine.
2. Install the free local speech to text model once: `pip install faster-whisper`. It runs on their computer at no
   cost; the first run downloads the model. Use `small` on a normal CPU, `base` or `tiny` if it is slow,
   `medium` or `large-v3` for hard accents if they have a strong machine.
3. Transcribe and match:
   ```bash
   python3 $VT/tools/voiceover.py sync recording.m4a --language en --model small
   ```
   (`--language` takes the speech language code, for example `hi`, `kn`, `ta`.)
4. Read the report. `NOT MATCHED` beats get no audio and keep their old timing. For each one either ask the user to
   record that line again, or change the script's `nar` to what they actually said. `WEAK MATCH` beats are worth a listen.
5. `python3 $VT/tools/voiceover.py report` shows the new running time and any beat without audio.

## Path B: text to speech

1. Pick the voice with the user and write `$LESSON/voice.json` (see `templates/voice.json`).
   - Free and local, no account: `piper` (pip install piper-tts, then download a voice .onnx and .json from the
     Piper voices list), `kokoro` (pip install kokoro soundfile), `espeak` (apt install espeak-ng, robotic, good for tests).
   - Paid, with their own key: `openai`, `elevenlabs`, `google`, `azure`. The key goes in an environment variable or in
     `$LESSON/.env` (see `templates/env.example`). Never put a key in the script, in voice.json, in chat logs or in git.
2. Get the estimate first:
   ```bash
   python3 $VT/tools/voiceover.py tts
   ```
   For a paid provider it prints the character count and stops. Look up the provider's current price, put it in
   `price_per_million_chars`, run again to get the money estimate, and show it to the user. Run with `--approve`
   only after they say yes. Clips already made are reused, so a rerun after a script change pays only for changed beats. `--scenes id1,id2` redoes only those scenes and keeps the other timings.
3. Text to speech makes one clip per beat, so timing is exact and no speech to text is needed.

## Both paths: render and mux

```bash
python3 $VT/tools/render_all.py $LESSON/silent.mp4                 # render again: the timing changed
python3 $VT/tools/voiceover.py mux $LESSON/silent.mp4 $LESSON/<name>.mp4
python3 $VT/tools/check_video.py $LESSON/<name>.mp4 --audio
python3 $VT/tools/export_text.py $LESSON/<name>-narration-transcript.md $LESSON/<name>.srt
```

`mux` places each beat's audio at its beat start, normalises loudness to about -14 LUFS (two-pass loudnorm), and
encodes AAC 192k. With a recording, the .srt cues start when the words are actually spoken.

## Rules

- No paid call without the estimate shown and the user's yes. Never test a paid provider on the user's key without asking.
- If the user's approval gate already passed and the voice changes the length a lot, show the new running time.
- Delete `timings.json` to go back to the silent word-count timing.
