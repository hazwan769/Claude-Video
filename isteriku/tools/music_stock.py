"""v8 soundtrack: licensed stock track "Forever Love" (Ahjay Stelino, Mixkit, Mixkit Stock Music
Free License) edited to 40 s, plus the same procedural paper SFX on cues.json.

Usage (from the project folder):
  python3 tools/music_stock.py   -> assets/audio/soundtrack.wav (-16 LUFS target)

Source: assets/audio/stock/mixkit_38_forever_love.mp3 (https://assets.mixkit.co/music/38/38.mp3,
not committed). The track is 75 BPM, 4/4, bar = 3.2 s; bar downbeats were measured from onsets.

Edit (bar-aligned, equal-power crossfades of 0.25 s ending just after each downbeat):
  S1  source 0.10-27.36 s (intro + first theme, bars 0-7), time-stretched by +1.3% (atempo,
      pitch unchanged) so that the next downbeat lands at output 26.90 s
  S2  source 75.35-81.77 s (bar 23 = dominant, bar 24 = loudest tonic bar): bar 24 lands on
      "bertemu" at output 30.10 s
  S3  source 100.96 s to the end (the track's own final bar and decay) from output 33.32 s
"""
import json
import re
import subprocess
import numpy as np

SR = 48000
SRC = "assets/audio/stock/mixkit_38_forever_love.mp3"
XF = 0.25                      # crossfade length (s); ends POST s after the downbeat
POST = 0.04
rng = np.random.default_rng(1406)
cues = json.load(open("cues.json"))
TOTAL = float(cues["total"])
N = int(TOTAL * SR)
FINALE = [c["t"] for c in cues["cues"] if c["kind"] == "finale"][0]


def decode(start, dur, tempo=1.0):
    af = f"atempo={tempo:.6f}" if abs(tempo - 1) > 1e-6 else "anull"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.4f}", "-t", f"{dur:.4f}", "-i", SRC,
                          "-af", af, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)


# (source start of the segment's first downbeat, output time of that downbeat, source end or None)
S1_SRC0, S1_SRC1, S1_OUT1 = 0.10, 27.36, 26.90
S2_SRC, S2_OUT, S2_LEN = 75.35, S1_OUT1, 81.77 - 75.35
S3_SRC, S3_OUT = 100.96, S2_OUT + (81.77 - 75.35)
tempo = (S1_SRC1 - S1_SRC0) / S1_OUT1

music = np.zeros((N + SR, 2))
# S1, stretched; runs POST past its end so it can crossfade out
s1 = decode(S1_SRC0, (S1_SRC1 - S1_SRC0) + POST * tempo + 0.02, tempo)
music[: len(s1)] += s1[: len(music)]
segments = [(S2_SRC, S2_OUT, S2_LEN), (S3_SRC, S3_OUT, TOTAL - S3_OUT)]
prev_end = S1_OUT1
for src, out, length in segments:
    pre = XF - POST
    seg = decode(src - pre, length + pre + POST + 0.02)
    a = int(round((out - pre) * SR))
    k = int(round(XF * SR))
    # equal-power crossfade: fade out what is there, fade in the new segment
    ramp = np.linspace(0, 1, k)
    fade_out = np.ones(len(music))
    fade_out[a: a + k] = np.cos(ramp * np.pi / 2)
    fade_out[a + k:] = 0
    music *= fade_out[:, None]
    seg = seg[: len(music) - a]
    seg[:k] *= np.sin(ramp * np.pi / 2)[:, None]
    music[a: a + len(seg)] += seg
music = music[:N]
t = np.arange(N) / SR
music *= np.where(t > TOTAL - 0.4, np.clip((TOTAL - t) / 0.4, 0, 1), 1)[:, None]   # tiny safety fade


def lufs(x):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(),
                       capture_output=True).stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", p)[-1])


# --------------------------- SFX (same as v2-v7) ----------------------------

def fft_band(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))


def sfx_paper_move(vel=0.18):
    n = int(0.28 * SR)
    tt = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 700, 6000)
    env = np.sin(np.pi * np.minimum(1, tt / 0.28)) ** 1.5 * np.exp(-tt / 0.2)
    return s * env * (1 + 0.5 * fft_band(rng.normal(0, 1, n), 30, 120)) * vel


def sfx_tick(vel=0.14):
    n = int(0.03 * SR)
    tt = np.arange(n) / SR
    return fft_band(rng.normal(0, 1, n), 2000, 7000) * np.exp(-tt / 0.004) * vel


def sfx_marker(vel=0.06, dur=0.4):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 2500, 9000) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * tt))
    return s * np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.08).clip(0, 1) * vel


def sfx_whoosh(vel=0.16, dur=0.4):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 400, 5000)
    return s * (tt / dur) ** 1.5 * np.exp(-((tt - dur * 0.75) / (dur * 0.25)) ** 2) * vel


sfx = np.zeros((N, 2))
fns = {"move": sfx_paper_move, "tick": sfx_tick, "mark": sfx_marker, "whoosh": sfx_whoosh}
for c in cues["cues"]:
    fn = fns.get(c["kind"])
    if fn:
        b = fn()
        i = int(round(c["t"] * SR))
        j = min(N, i + len(b))
        sfx[i:j] += (b[: j - i] * np.sqrt(0.5))[:, None]

# music to about -16 LUFS; SFX at the same level relative to the music as in v7 (0.72 = -2.8 dB)
music *= 10 ** ((-16.3 - lufs(music)) / 20)
mix = music + 0.72 * sfx
mix *= 10 ** ((-16.0 - lufs(mix)) / 20)
peak = np.max(np.abs(mix))
# the stock track has sharp peaks: a gentle look-ahead limiter at -1 dBFS keeps -16 LUFS without clipping
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "alimiter=limit=0.89:attack=5:release=80:level=disabled:asc=1",
                "-c:a", "pcm_s16le", "assets/audio/soundtrack.wav"], input=mix.astype(np.float32).tobytes(), check=True)
print(f"tempo S1 x{tempo:.4f}; bar 24 at {S2_OUT + (78.57 - 75.35):.2f}s (finale cue {FINALE}); "
      f"ending bar at {S3_OUT:.2f}s; peak {20 * np.log10(peak):.1f} dBFS before limit")
