---
name: asli-hero-short
description: Make a ~30-35 s Hindi YouTube Short / Facebook Reel telling the true story of an unsung Indian hero (one ordinary person against something impossible), in a flat 2D hand-drawn comic style, with Nano Banana stills and Veo clips in Google Flow, an ElevenLabs narrator, and an ffmpeg edit with word-by-word captions. Based on the Dashrath Manjhi Short ("Ek hathode se poora pahad kaise kaata?"), which out-performed every other Short on the channel. Use when the user asks for "an asli hero video", "a video like the Dashrath / pahad video", "a true-story Short in that 2D style", or names a real Indian person whose story should become a Short.
---

# Asli Hero Short

A vertical 9:16 Short, 28–35 s, Hindi narration, flat 2D comic look. One real Indian person, one impossible task, one number that proves it.

Reference episode: `examples/010-jungle-wala-ladka/` (Jadav Payeng, the Forest Man: full kit and the `story.json` used for the render).
Image and clip prompt templates: `references/prompt_template.md`.

## Why the format works
- One ordinary person against something huge (a man and a mountain, a boy and a desert of sand).
- Emotion in order: the stakes, the loss or the problem, the decision, people laughing, the win.
- A concrete prop and a concrete number (hammer, 22 years, 55 km down to 15 km; 550 hectares).
- One short line the hero says on camera.

Fixes that YouTube Studio's Ask Studio gave after the first story (build them in every time):
- 28–34 s. The 44 s version lost viewers at about 0:20.
- Stakes in the first frame and the first line. Who, where and the problem are done by about 8 s.
- End on a question that loops back to the opening hook and make the last shot match the first. No "follow karo" outro (see the update below).
- Title: the question plus one emoji, at most two hashtags. Put the rest in the description.

## 1. Pick the story
- True and verifiable, about an unsung or ordinary Indian. Not a politician. No gore, nothing that reads as medical or money advice.
- Note one or two reliable sources (government page, BBC, The Hindu, award lists). If figures differ between sources, use the one most agree on, or say "kaha jaata hai".
- Show the person as a stylised cartoon, never a likeness of a real photo.

## 2. Write the kit (`episodes/NNN-slug/episode.md`)
Beat sheet, 70–85 spoken words:

| Time | Beat | What |
|---|---|---|
| 0–3 | Stakes | The impossible thing and the hero, in one line. Big title caption. |
| 3–8 | Who + why | Place, year, name, the problem, in one breath. |
| 8–11 | Hero line | Under 6 words, said on camera (Flow dialogue clip). |
| 11–19 | Struggle | People laughed; he kept going every day. |
| 19–26 | Payoff | The number. |
| 24–28 | Loop question | One emotional line, then a direct question that leads back into the opening hook. Last shot matches the first. |

The kit has: story in one line, fact check with sources, title, script table, narration in Devanagari (write English and number words the way they are spoken), the hero line, a character sheet prompt, 5 start stills, 5 Flow clip prompts, captions and the upload pack. Copy the shape of `examples/010-jungle-wala-ladka/episode.md`.

## 3. Images: Nano Banana in Google Flow (0 credits)
- New Flow project, Image mode, 9:16.
- Generate the character sheet, then 5 start stills, one for the first shot of each clip.
- Paste the full character description into every still prompt (not only "same character"), and end every prompt with the style lock from `references/prompt_template.md` section 2.

## 4. Clips: Veo 3.1 Lite in Flow (10 credits each)
- Video mode, Frames, Veo 3.1 Lite, x1. Add the still with "+", pick it from the asset search, then "Add to prompt".
- Four multi-shot clips (three shots with hard cuts) and one dialogue clip, using the templates in `references/prompt_template.md` section 5.
- Write "Vertical portrait format", not "Vertical 9:16": Veo once printed "9:16" as text on the frame. Also add "No text, no numbers, no subtitles anywhere in the frame."
- No body falls or injury on screen: show an object instead.
- Make clip 1 first and check it before spending credits on the rest. Never retry a clip without the user's OK; fix it in the edit instead (trim, crop, a still with a slow zoom).
- After queuing, confirm every clip is actually generating and that credits went down by 10 for each. One submit can silently fail.

Saving files when downloads are blocked: run `scripts/receive.py <incoming folder>` (port 8767). On the Flow edit page, add a button that opens `http://127.0.0.1:8767/` as a popup (a click is needed for the popup), fetch `video.currentSrc` as a blob and `postMessage({name, blob})` to the popup.

## 5. Narration: ElevenLabs
- Text to Speech, voice "Brian - Deep, Resonant and Comforting", paste the Devanagari narration as one block.
- To save it: patch `window.fetch` to keep clones of responses whose URL contains `/audio`, open the History tab, click the take (it loads `/v1/history/<id>/audio`), then post the captured blob to the receiver.
- Measure pauses with `ffmpeg -af silencedetect=n=-35dB:d=0.25`. If the narration runs long, speed it up with `atempo` (up to about 1.12), then insert a 2.6 s silence where the hero's line goes, giving `narration_gap.mp3`.

## 6. Edit: `scripts/edit_story.py`
Write `story.json` (see the example):
- `seg`: `[source, in, out, length on timeline, clip volume, optional ffmpeg filter]`. The source is in `clips/`, or a `.png` in `stills/` (it gets a slow zoom). Keep each segment at 2.6 s or less, cut inside a single shot (check frame strips first: `ffmpeg -vf "fps=1.25,scale=150:-1,tile=10x1"`), and use the hero clip's own audio at volume 1.0.
- `phrases`: `[start, end, text]` from the silence times, after the speed change and the gap.
- `key`: words shown in yellow. `title`: big text for the first 2.4 s. `end`: small closing text ("Agla asli hero tum batao"). `nar`: `narration_gap.mp3`.
- The segment lengths must add up to `dur`.

Run `python scripts/edit_story.py <episode folder>` (needs ffmpeg and numpy). It builds the score, burns in 2-word captions and mixes the audio to -14 LUFS. Check a frame strip of `final.mp4` before calling it done.

## 7. Upload pack
- Title: `<question>? <emoji> #PuranaBharat #AsliHero` (under 60 characters before the hashtags).
- Description: two lines with searchable names and places, then "Agla asli hero tum batao 👇", then 3–5 hashtags. No "like and subscribe".
- Pinned comment: an easy one-line question ("Tumhare gaon ka asli hero kaun hai?").
- Altered or synthetic content: No for 2D cartoon. Not made for kids. Publish 6:00–8:30 PM IST.

## Ask Studio update (2026-12-06 night): why growth stops at 700-4,500 views
- Stayed to watch is 55-58%; Shorts that break out keep 70%+. Average viewed 55-68%. 0 shares, almost 0 comments.
- Titles must be Hinglish like the narration. English titles over Hindi audio lowered stayed-to-watch.
- First frame shows the result or the contrast, and the first line is the full question with the number (e.g. "Ek 16 saal ke ladke ne akela 1,360 acre ka jungle kaise uga diya?"). A one-word title card like "ALONE" is too vague.
- Length 25-30 s. Cut the pauses between sentences so a new visual or beat lands every 2 seconds.
- No "follow karo" outro: viewers swipe away when they hear it. End on a question that loops into the first line (see the 2026-12-08 update). (This replaces the earlier "series line" advice.)
- Pinned comment and closing question: something answerable in 2 seconds (Haan ya Naa, one word), not "agla kissa tum batao".
- Description: 2-3 sentences with the searchable names and places ("Jadav Payeng story in Hindi").

## Ask Studio update (2026-12-08): Thimmakka and Chola Navy
Chola Navy kept 79% average viewed but only 46% stayed to watch: half the viewers swiped in the first 2 seconds. Thimmakka started at 69% stayed to watch but 58% average viewed. Fixes, compared with Talwar (3.1K) and Dak Chowki (1.6K):
- First line and first caption carry a big number or contrast ("1000 saal pehle 3000 km samundar kaise paar kiya?", "50 din ka safar 5 din mein?"), never a general "bina GPS kaise?".
- The first 2 seconds show the most action-packed shot (sparks flying, a runner sprinting, ships in waves). Never a still portrait or a "wait" caption such as "INTEZAAR KARO!".
- End on a direct question that loops back to the opening hook ("Toh... ab batao, 385 ped kisne paale?"), said in the narration, not only shown as a caption. This replaces "end on the emotional punchline": a statement ending cut rewatches short.
- Ask Studio also said to keep a realistic style. The channel's numbers disagree for hero stories (Dashrath 4.7K and Jadav 2.2K are 2D), so keep 2D for Asli Hero and check again when there is more data.
- One Short per day: two on one day split the feed testing, and one of them stalls.

## Viral checklist (2026-12-10)
Full guide: `references/viral_checklist.md` (the full step-by-step guide and a master prompt). No Short is guaranteed to go viral; these rules raise the odds on every one.
- **Pick the story by score.** Write 5 candidates and score each 1–10 on: mass curiosity, mute test (first shot exciting with no sound), "ye pata tha?" (would a parent forward it on WhatsApp), comment debate, and timing (ties to what India is talking about this week). Make only one that scores 40+/50. Search YouTube for Hindi Shorts on it first: 1M+ views on others means proven demand.
- **Targets to check in Studio at 1 h, 6 h and 24 h:** stayed to watch 75%+, average viewed 70%+, shares and 20+ comments in the first hour. Low stayed-to-watch means a weak first 2 s; low average viewed means the middle drags; low shares means no repeatable "ye sach mein hua tha" line; low comments means the closing question isn't two-sided.
- **One share line.** One sentence a 12-year-old could repeat to a friend, placed right before the loop question.
- **India angle.** Pride in Indian grit and ingenuity is why people share, but keep every number true and sourced. No religious, caste or political flashpoints.
- **First hour.** Reply to every comment with a question back. Share to your own WhatsApp status. Cross-post natively to Instagram and Facebook Reels the same day. Don't delete and re-upload a slow Short.
- **If one takes off,** make 2–3 follow-ups on the same theme within 48 hours, still one Short a day.
- **Pre-upload pass/fail:** action shot at 0 s, number or contrast in the first line, 25–30 s, a new beat every 2 s, one share line, loop question said in the narration, no outro, facts sourced, Hinglish title under 60 characters.
