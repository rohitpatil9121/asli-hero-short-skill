# asli-hero-short

A Claude Code skill for making 30–35 s Hindi Shorts about true stories of unsung Indian heroes, in a flat 2D comic style: Google Flow (Nano Banana stills, Veo 3.1 Lite clips), ElevenLabs narration, and an ffmpeg edit with word-by-word captions.

## Install
```
git clone <this repo> ~/.claude/skills/asli-hero-short
```
Requirements: Python 3 with numpy, and ffmpeg on PATH.

## Contents
- `SKILL.md`: the whole workflow, from picking a story to the upload pack.
- `references/prompt_template.md`: style lock, character sheet, still and Flow clip prompts.
- `scripts/edit_story.py`: renders `final.mp4` from an episode's `story.json`.
- `scripts/make_score.py`: makes a simple background score.
- `scripts/receive.py`: local receiver that saves clips and audio sent from the browser.
- `examples/010-jungle-wala-ladka/`: a complete kit and `story.json` (Jadav Payeng, the Forest Man of India).
