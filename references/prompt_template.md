# Kissa Asli Hai: prompt template (tested on Episode 001, 2026-12-05)

Order: 1 script (Claude) → 2 character sheet → 3 start stills (Gemini) → 4 five Flow clips → 5 voice (ElevenLabs) → 6 edit (`scripts/edit_001.py` as the base).
Fill everything in `<angle brackets>`.

---

## 1. Script prompt (paste into Claude)
```
Write a 40-second YouTube Short for my channel Kissa Asli Hai (true Indian stories,
Hindi narration, Zelva-style 2D comic animation).
Story: <true story + one reliable source>.
Give me:
1. Title: a paradox about one person, under 40 characters, one emoji.
2. First-frame word (one word, e.g. ALONE).
3. Narration in Hindi, 90-100 words, present tense, short sentences.
   Line 1 = the most shocking moment. Last line = answers the title + "Aur ye kissa asli hai."
   Include ONE short line the main character says himself (under 6 words).
   Give it in Roman Hindi and Devanagari.
4. Five Flow clips. Each clip = 2 or 3 shots with hard cuts, using my clip template.
   Say which start still each clip needs.
5. A fact check: the claim plus where to verify it.
No gore, no weapons pointed at people, no injuries on screen.
```

## 2. Style lock (end of every image prompt)
```
Flat 2D hand-drawn indie comic illustration, clean black ink line art, simple flat
colours, rosy pink blush circles on cheeks, small round eyes with white highlight,
softly blurred background with warm bokeh, strong warm orange backlight, risograph
paper grain. Vertical 9:16. No text. Not 3D, not anime, not photorealistic.
```

## 3. Character sheet (Gemini, first message of a new chat)
```
Create an image, vertical 9:16: Character reference sheet of <name>, <age>, <skin,
hair, face>, <clothes>, <one signature prop>, <expression>, front view and
three-quarter view side by side, plain light cream background. [STYLE LOCK]
```

## 4. Start still (same Gemini chat, one per Flow clip)
```
New image. Same character <name> as the reference sheet earlier in this chat.
<shot type: wide / medium / close-up / low angle> of <name> <doing one thing> in
<place, era, time of day>, <lighting>. [STYLE LOCK]
```
Make 5 stills: one for the first shot of each Flow clip.

## 5. Flow clip (Video → Frames, Start = the still, Veo 3.1 Lite, 9:16, x1 = 10 credits)

### Multi-shot clip (use for 4 of the 5 clips)
```
Flat 2D hand-drawn indie comic animation, keep the exact art style, ink lines,
colours and character from the start image. Vertical 9:16. Three quick shots with
hard cuts:
Shot 1 (0-3s): <what is in the start image> <one action>, <camera: slow push-in /
pan / tracks beside him>.
Shot 2 (3-5s): hard cut to <wide or close-up> of <new thing>, <one action>,
<camera>.
Shot 3 (5-8s): hard cut to <new thing>, <one action>, <camera>.
2D cel animation, painted backgrounds with warm bokeh, orange backlight, paper
grain. No text, no subtitles. No dialogue, only <3 sounds: wind, footsteps, clinks>.
```

### Dialogue clip (use for the 1 clip where the character speaks)
```
Flat 2D hand-drawn indie comic animation, keep the exact art style, ink lines,
colours and character from the start image. Vertical 9:16. One continuous shot,
medium close-up of <name> at <time of day>, he fills most of the frame.
<emotion on his face>. He looks <direction>, then looks straight ahead and speaks
in Hindi, <slowly and firmly>: "<line in Roman Hindi>". Slow push-in on his face
while he speaks. Nothing in the foreground. 2D cel animation, warm bokeh
background, orange rim light, paper grain. All speech in Hindi, no English
dialogue. No text, no subtitles.
```

Rules that worked:
- Describe new characters fully inside the clip prompt (e.g. "Falguni, the village woman in a red saree"); the start image only fixes the first shot.
- Say "No person falls on screen" for any accident; show the object instead (the pot).
- Make Clip 1 first and check it before spending the other 40 credits.

## 6. Voice (ElevenLabs, Eleven Multilingual v2)
- Narrator: "Brian - Deep, Resonant and Comforting", whole narration in one generation (Devanagari).
- The character's line comes from the Flow dialogue clip; mute the narration over it.

## 7. Edit
Copy `scripts/edit_001.py` to `edit_NNN.py` and change only:
- `SEG`: which clip, in/out seconds, length on the timeline (find cut points with
  `ffmpeg -i clipN.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -`).
- `PHRASES`: narration lines with start/end times (pauses from
  `ffmpeg -i narration.mp3 -af silencedetect=n=-35dB:d=0.3 -f null -`).
- `KEY`, the title word in `make_ass`, and the mute window for the character's line.
