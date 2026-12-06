"""Synthesises an original cinematic score for episode 001: a low minor drone that lifts to major at the payoff.

Usage:  python scripts/make_score.py <out.wav> <seconds> <lift_at_seconds>
"""
import sys, wave
import numpy as np

SR = 44100


def pad(freqs, dur, amp):
    t = np.arange(int(SR * dur)) / SR
    sig = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t + 0.5) for f in freqs)
    trem = 0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t)
    env = np.minimum(1, np.minimum(t / 2.0, (dur - t) / 2.0))  # 2 s fade in and out
    return sig * trem * env * amp / len(freqs)


def boom(dur=1.6, amp=0.9):
    t = np.arange(int(SR * dur)) / SR
    return np.sin(2 * np.pi * (55 * np.exp(-t * 1.5)) * t) * np.exp(-t * 3) * amp


def heartbeat(n, gap=0.9, amp=0.6):
    out = np.zeros(int(SR * gap * n))
    t = np.arange(int(SR * 0.15)) / SR
    thump = np.sin(2 * np.pi * 50 * t) * np.exp(-t * 30) * amp
    for i in range(n):
        for off in (0, 0.25):
            s = int(SR * (i * gap + off))
            out[s:s + len(thump)] += thump * (1 if off == 0 else 0.6)
    return out


def main():
    out, secs, lift = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    mix = np.zeros(int(SR * secs))
    def add(sig, at):
        s = int(SR * at); e = min(len(mix), s + len(sig)); mix[s:e] += sig[:e - s]
    # A minor drone, then C major lift at the payoff
    add(pad([110.0, 130.81, 164.81, 220.0], lift + 2, 0.35), 0)
    add(pad([130.81, 164.81, 196.0, 261.63, 329.63], secs - lift, 0.42), lift)
    add(boom(), 0.0)          # opening hit
    add(heartbeat(4), 21.0)   # Dashrath's vow
    add(boom(2.2, 1.0), lift) # payoff hit
    mix /= max(1e-9, np.abs(mix).max()) / 0.8
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    print("wrote", out)


if __name__ == "__main__":
    main()
