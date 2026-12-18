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

## Use with other tools

Give `AGENTS.md` to the agent as its instructions (Codex, Gemini CLI, Antigravity, Cursor and others read an
`AGENTS.md` in the project folder). It lists the rules and every command; the `skills/*/SKILL.md` files have the
detail for each stage. The video's look comes from the toolkit's code, so it stays the same with any model. The research
and the narration depend on the model, which is why every stage ends with a check that must pass and the user approves
before the full render.

## Templates

`templates/` holds starting files for a new video: `outline.txt`, `facts.json`, `script_skeleton.py`,
`banned-words.txt`, `voice.json` and `env.example`.

## Money and keys

Nothing here spends money on its own. Paid voices print the character count and a cost estimate and only run with
`--approve`. API keys go in environment variables or a `.env` file, never in the code.
