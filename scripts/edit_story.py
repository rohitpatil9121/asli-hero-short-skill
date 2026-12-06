"""Renders episodes/<slug>/final.mp4 for story Shorts made of Flow clips (2D or realistic).

Reads episodes/<slug>/story.json:
{
  "dur": 32.0, "lift": 23.5,
  "seg": [["clip1.mp4", 0.0, 2.6, 2.4, 0.5], ...],    # source in clips/ (or stills/*.png), in, out, length on timeline, clip volume, optional ffmpeg filter (e.g. crop or delogo)
  "phrases": [[0.0, 2.8, "Ek Indian ladki ko..."], ...],
  "key": ["PAKISTAN", "AWARD"],
  "title": "PAKISTAN NE BHI?",                       # big text for the first 2.4 s
  "end": "Toh ab batao",                             # small text over the last 2 s ("" for none)
  "mute": [15.0, 17.0]                               # narration muted while the character speaks (optional)
}
Narration: audio/narration.mp3. Score: made by make_score.py from the 2D channel.
Usage: python scripts/edit_story.py <slug or episode folder>
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_score.py")
FPS = 30
YELLOW, WHITE = "&H003FD2FF&", "&H00FFFFFF&"


def ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def make_ass(path, cfg):
    key = {k.upper() for k in cfg.get("key", [])}
    ev = []
    for a, b, text in cfg["phrases"]:
        words = text.upper().replace("...", "").replace('"', "").split()
        step = (b - a) / len(words)
        for i, w in enumerate(words):
            c0 = i - i % 2                       # 2-word chunks
            chunk = words[c0:c0 + 2]
            parts = []
            for j, x in zip(range(c0, c0 + 2), chunk):
                bare = x.strip(",.?!:;")
                if j == i or bare in key:
                    col = YELLOW
                    size = "{\\fscx112\\fscy112}" if bare in key else ""
                    parts.append(f"{{\\c{col}}}{size}{x}{{\\fscx100\\fscy100}}{{\\c{WHITE}}}")
                else:
                    parts.append(x)
            ev.append(f"Dialogue: 0,{ts(a + i * step)},{ts(a + (i + 1) * step)},W,,0,0,0,,"
                      f"{{\\fscx115\\fscy115\\t(0,90,\\fscx100\\fscy100)}}{' '.join(parts)}")
    if cfg.get("title"):
        ev.append(f"Dialogue: 0,{ts(0)},{ts(2.4)},T,,0,0,0,,{cfg['title'].replace(' ', '\\N', 1) if len(cfg['title']) > 12 else cfg['title']}")
    if cfg.get("end"):
        ev.append(f"Dialogue: 0,{ts(cfg['dur'] - 2.2)},{ts(cfg['dur'])},S,,0,0,0,,{cfg['end']}")
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Impact,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,3,2,60,60,560,1
Style: T,Impact,170,&H0000E1FF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,10,0,8,40,40,230,1
Style: S,Impact,80,&H0000E1FF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,6,2,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def main():
    slug = sys.argv[1]
    E = (slug if os.path.isdir(slug) else f"{ROOT}/episodes/{slug}").replace("\\", "/")
    cfg = json.load(open(f"{E}/story.json", encoding="utf-8"))
    DUR, SEG = cfg["dur"], cfg["seg"]
    total = sum(s[3] for s in SEG)
    assert abs(total - DUR) < 0.05, f"segments add up to {total}, dur is {DUR}"
    subprocess.run(["python", SCORE, f"{E}/audio/score.wav", str(DUR), str(cfg.get("lift", DUR * 0.7))], check=True)
    make_ass(f"{E}/captions.ass", cfg)

    inputs, parts, lab = [], [], []
    for i, (src, a, b, d, vol, *fx) in enumerate(SEG):
        if src.endswith(".png"):
            inputs += ["-i", f"{E}/stills/{src}"]
            n = round(d * FPS)
            parts.append(f"[{i}]scale=1080:1936,crop=1080:1920,scale=2160:3840,zoompan=z='1.0+0.15*on/{n}':"
                         f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps={FPS},setsar=1[v{i}]")
            parts.append(f"anullsrc=r=44100:cl=stereo,atrim=0:{d}[a{i}]")
        else:
            inputs += ["-i", f"{E}/clips/{src}"]
            k = d / (b - a)
            parts.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k:.4f},{fx[0] + ',' if fx else ''}scale=1080:1920:force_original_aspect_ratio=increase,"
                         f"crop=1080:1920,fps={FPS},setsar=1,trim=0:{d}[v{i}]")
            parts.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo,"
                         f"volume={vol},apad,atrim=0:{d}[a{i}]")
        lab.append(f"[v{i}][a{i}]")
    n = len(SEG)
    parts.append("".join(lab) + f"concat=n={n}:v=1:a=1[base][fx]")
    ass = f"{E}/captions.ass".replace(":", "\\:")
    parts.append(f"[base]subtitles='{ass}',noise=alls=5:allf=t[v]")
    nar, sc = n, n + 1
    inputs += ["-i", f"{E}/audio/" + cfg.get("nar", "narration.mp3"), "-i", f"{E}/audio/score.wav"]
    m = cfg.get("mute")
    vol = f"'if(between(t,{m[0]},{m[1]}),0,1.6)':eval=frame" if m else "1.6"
    parts.append(f"[{nar}]aformat=sample_rates=44100:channel_layouts=stereo,volume={vol},apad,asplit[nar][key]")
    parts.append(f"[{sc}]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.14[sc]")
    parts.append(f"[sc][key]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[duck]")
    parts.append(f"[nar][fx][duck]amix=inputs=3:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    out = f"{E}/final.mp4"
    cmd = ["ffmpeg", "-y", "-v", "warning", *inputs, "-filter_complex", ";".join(parts),
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-pix_fmt", "yuv420p", "-crf", "18",
           "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", str(DUR), out]
    subprocess.run(cmd, check=True)
    print("done", out)


if __name__ == "__main__":
    main()
