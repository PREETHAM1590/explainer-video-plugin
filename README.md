# Explainer Video plugin

Skills for making long, flat cartoon explainer videos with
[video-toolkit](https://github.com/PREETHAM1590/video-toolkit): research with fact checks, scene planning and script,
layout checks with an approval step before rendering, voiceover sync, and final checks with transcript and subtitles.

## Skills

| Skill | What it does |
| --- | --- |
| `explainer-video` | Start here. Asks what it needs, then runs the other skills in order. |
| `research-and-fact-check` | Outline of every subtopic, facts with two sources each, sources note. |
| `scene-planning-and-script` | Turns the outline into scenes and beats that pass the script checker. |
| `build-and-render` | Layout check, still review, contact sheets, **your approval**, then the full render. |
| `voiceover-sync` | Your own recording (free local Whisper), a free voice, or a paid voice with your own key, synced beat by beat. |
| `quality-checks-and-subtitles` | Final checks on the video, transcript and .srt export. |
| `youtube-engagement` | Hook, pacing and retention check, titles, thumbnail brief, chapters and description for YouTube. |

## Install in Claude Code

The toolkit repository is private, so your GitHub account needs access to it.

```bash
claude plugin marketplace add PREETHAM1590/explainer-video-plugin
claude plugin install explainer-video-plugin@preetham-video-tools
git clone https://github.com/PREETHAM1590/video-toolkit.git
```

Then ask: "Make an explainer video on <topic>", and point Claude at the video-toolkit folder.

## Windows

Everything works on Windows 10 and 11 as well as Linux and macOS. Set up the toolkit once in PowerShell (details in
the toolkit's README):

```powershell
winget install Python.Python.3.12       # or python.org; tick "Add python.exe to PATH"
winget install Gyan.FFmpeg              # ffmpeg and ffprobe; open a new terminal afterwards
git clone https://github.com/PREETHAM1590/video-toolkit.git
cd video-toolkit
python -m pip install -r requirements.txt
python lesson\lesson.py total           # prints about 2615.4 62
```

Claude Code on Windows normally runs the skills' commands in Git Bash, so they work as written, except that Python is
`python` there, not `python3`. Each skill says so, and shows the PowerShell form of the few lines that differ.

## Install in other tools

The same `skills/` folders work in other tools that read the open agent skills format. `install.py` copies them
(with `templates/`) into the folder those tools read; nothing is kept twice in this repo.

```bash
git clone https://github.com/PREETHAM1590/explainer-video-plugin.git
git clone https://github.com/PREETHAM1590/video-toolkit.git
cd explainer-video-plugin
python3 install.py              # copies the skills to ~/.agents/skills
python3 install.py --cline      # Cline only: also copies them to ~/.cline/skills
```

Restart the tool, then ask: "Make an explainer video on <topic>", and point it at the video-toolkit folder.
On Windows run `python install.py` (or `py install.py`) instead: the skills go to `C:\Users\<you>\.agents\skills`.
After a `git pull` here, `python3 install.py --check` says whether the copies are out of date; run `install.py`
again to update them. Both cover the Cline copy too once it has been installed. To install for one project only,
add `--project <folder>` (and use it again for `--check` and updates).

The script only replaces skill folders it installed itself. If a folder with one of these skill names is already
there, it stops and changes nothing; move that folder away, or add `--force` to replace it.

| Tool | How it gets the skills | Extra step |
| --- | --- | --- |
| OpenAI Codex (CLI, app, IDE) | `~/.agents/skills` | none |
| Cursor | `~/.agents/skills` | none |
| Gemini CLI | `~/.agents/skills` | none |
| GitHub Copilot (CLI, and agent mode in VS Code) | `~/.agents/skills` | none; needs a recent VS Code |
| Devin Local and Devin CLI (were Windsurf) | `~/.agents/skills` | none |
| Cline | `~/.cline/skills` | `python3 install.py --cline` |
| Aider | use `AGENTS.md` instead of skills | `aider --read <path to this repo>/AGENTS.md` |

These steps follow each tool's documentation; only Claude Code has been run with this plugin.

**Without skills (any agent with a shell).** Give `AGENTS.md` to the agent as its instructions, or start the agent in
this folder: Codex, Cursor, GitHub Copilot, Devin and Cline read `AGENTS.md` on their own, and `.gemini/settings.json`
and `.aider.conf.yml` here make Gemini CLI and Aider read it too. It lists the rules and every command; the
`skills/*/SKILL.md` files have the detail for each stage.

The video's look comes from the toolkit's code, so it stays the same with any model. The research
and the narration depend on the model, which is why every stage ends with a check that must pass and the user approves
before the full render.

## Templates

`templates/` holds starting files for a new video: `outline.txt`, `facts.json`, `script_skeleton.py`,
`banned-words.txt`, `voice.json` and `env.example`.

## Money and keys

Nothing here spends money on its own. Paid voices print the character count and a cost estimate and only run with
`--approve`. API keys go in environment variables or a `.env` file, never in the code.
