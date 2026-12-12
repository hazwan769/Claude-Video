"""Original procedural soundtrack + paper SFX for "Isteriku" (no samples, no external music).

Usage (from the project folder):
  python3 tools/music.py            -> assets/audio/soundtrack_raw.wav
  then ffmpeg loudnorm (see README) -> assets/audio/soundtrack.wav

Reads cues.json so every SFX lands on the same time as its visual cue.
Music: F major, 72 BPM, soft felt-piano arpeggios, warm pad, brushed percussion.
All noise uses a fixed seed: identical output on every run.
"""
import json
import wave
import numpy as np

SR = 48000
BPM = 72.0
BEAT = 60.0 / BPM
BAR = BEAT * 4
rng = np.random.default_rng(2026)

cues = json.load(open("cues.json"))
TOTAL = float(cues["total"])
N = int(TOTAL * SR)
mixL = np.zeros(N)
mixR = np.zeros(N)


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def place(buf, t, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N:
        return
    j = min(N, i + len(buf))
    seg = buf[: j - i] * gain
    mixL[i:j] += seg * np.sqrt(0.5 * (1 - pan))
    mixR[i:j] += seg * np.sqrt(0.5 * (1 + pan))


def fft_band(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))


# ------------------------------- instruments -------------------------------

def piano(note, dur=2.2, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = midi(note)
    env = (1 - np.exp(-t / 0.004)) * np.exp(-t / (0.55 + 60 / f))
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2.003 * f * t) * np.exp(-t / 0.4)
         + 0.12 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t / 0.25))
    hammer = fft_band(rng.normal(0, 1, n), 800, 3000) * np.exp(-t / 0.006) * 0.05  # felt thump
    return (s * env + hammer) * vel


def pad(notes, dur, vel=0.12):
    n = int(dur * SR)
    t = np.arange(n) / SR
    att, rel = 1.2, 1.4
    env = np.minimum(1, t / att) * np.minimum(1, (dur - t) / rel).clip(0, 1)
    s = np.zeros(n)
    for k, nt in enumerate(notes):
        f = midi(nt)
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            s += np.sin(2 * np.pi * ff * t + k) + 0.25 * np.sin(2 * np.pi * 2 * ff * t)
    lfo = 1 + 0.08 * np.sin(2 * np.pi * 0.2 * t)
    return s * env * lfo * vel / len(notes)


def kick(vel=0.5):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 + 45 * np.exp(-t / 0.04)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.12) * vel


def shaker(vel=0.12):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 5000, 11000)
    return s * (1 - np.exp(-t / 0.008)) * np.exp(-t / 0.025) * vel


def rim(vel=0.15):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 1500, 4500) + 0.6 * np.sin(2 * np.pi * 1700 * t)
    return s * np.exp(-t / 0.012) * vel


def bell(note, vel=0.25, dur=3.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = midi(note)
    s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t / 0.5) + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t / 0.2)
    return s * (1 - np.exp(-t / 0.002)) * np.exp(-t / 1.4) * vel


# ---------------------------------- SFX ------------------------------------

def sfx_paper_move(vel=0.2):  # dry paper slide
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 700, 6000)
    env = np.sin(np.pi * np.minimum(1, t / 0.28)) ** 1.5 * np.exp(-t / 0.2)
    grain = 1 + 0.5 * fft_band(rng.normal(0, 1, n), 30, 120)
    return s * env * grain * vel


def sfx_tick(vel=0.16):  # paper tick
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    return fft_band(rng.normal(0, 1, n), 2000, 7000) * np.exp(-t / 0.004) * vel


def sfx_marker(vel=0.07, dur=0.4):  # marker stroke
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 2500, 9000)
    am = 0.6 + 0.4 * np.sin(2 * np.pi * 18 * t)
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.08).clip(0, 1)
    return s * am * env * vel


def sfx_whoosh(vel=0.18, dur=0.4):  # paper pulled away
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 400, 5000)
    env = (t / dur) ** 1.5 * np.exp(-((t - dur * 0.75) / (dur * 0.25)) ** 2)
    return s * env * vel


# --------------------------------- arrange ---------------------------------
# Progression (one chord per bar): Fmaj7, Am7, Dm7, Bbmaj7 (repeats)
CHORDS = [
    [53, 57, 60, 64],  # Fmaj7 (F3 A3 C4 E4)
    [57, 60, 64, 67],  # Am7
    [50, 53, 57, 60],  # Dm7
    [46, 50, 53, 57],  # Bbmaj7
]
bars = int(np.ceil(TOTAL / BAR))
scene_start = {s["id"]: s["start"] for s in cues["scenes"]}
INTRO = BAR                                # first bar: sparse piano only
PERC_IN = 2 * BAR                          # soft percussion enters after two bars
finale_t = [c["t"] for c in cues["cues"] if c["kind"] == "finale"][0]
BREAK = finale_t - 0.6                     # short breath before "bertemu"
END_FADE = TOTAL - 2.5

for b in range(bars):
    t0 = b * BAR
    ch = CHORDS[b % 4]
    # arpeggio pattern in eighths, sparse in the hook
    pattern = [0, 2, 3, 1, 2, 3, 1, 2] if t0 >= INTRO else [0, None, 2, None, 3, None, 1, None]
    for k, idx in enumerate(pattern):
        t = t0 + k * BEAT / 2
        if idx is None or t >= TOTAL - 1.0 or BREAK <= t < finale_t:
            continue
        note = ch[idx] + 12
        place(piano(note, vel=0.30 if k == 0 else 0.20), t, pan=-0.25 + 0.5 * (idx / 3))
    # bass note on the downbeat
    if t0 < TOTAL - 1.0 and not (BREAK <= t0 < finale_t):
        place(piano(ch[0] - 12, dur=3.0, vel=0.32), t0)
    # pad from scene 2
    if t0 >= INTRO:
        place(pad([n + 12 for n in ch], BAR + 0.8), t0, gain=1.0)
    # percussion: scenes 3-5, stops for the break
    for k in range(8):
        t = t0 + k * BEAT / 2
        if PERC_IN <= t < BREAK:
            place(shaker(vel=0.10 if k % 2 else 0.06), t, pan=0.3)
            if k in (0, 4):
                place(kick(vel=0.40), t)
            if k in (2, 6) and t >= scene_start["s4-mimpi"]:
                place(rim(vel=0.07), t, pan=-0.2)

# Finale: warm chord + bell on "bertemu"
place(pad([65, 69, 72, 76, 79], 6.0, vel=0.16), finale_t - 0.05)
place(piano(41, dur=4.0, vel=0.4), finale_t)
for k, nt in enumerate([77, 81, 84]):
    place(bell(nt, vel=0.12), finale_t + k * 0.12, pan=-0.3 + 0.3 * k)
# Closing: resolve on Fmaj9 under "Untuk isteriku."
close_t = scene_start["s6-penutup"]
for k, nt in enumerate([53, 60, 64, 67, 69]):
    place(piano(nt + 12, dur=3.8, vel=0.18), close_t + 0.75 + k * 0.09)

# Gentle music fade at the end
fade = np.ones(N)
i0 = int(END_FADE * SR)
fade[i0:] = np.linspace(1, 0, N - i0) ** 1.5
mixL *= fade
mixR *= fade

# Simple room: convolution with a short decaying noise tail (seeded)
ir_n = int(1.6 * SR)
ir_t = np.arange(ir_n) / SR
ir = rng.normal(0, 1, ir_n) * np.exp(-ir_t / 0.35)
ir = fft_band(ir, 200, 6000)
ir /= np.sqrt(np.sum(ir ** 2))


def conv(x, h):
    L = len(x) + len(h) - 1
    nfft = 1 << int(np.ceil(np.log2(L)))
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[: len(x)]


mixL = mixL + 0.22 * conv(mixL, ir)
mixR = mixR + 0.22 * conv(mixR, ir)

# SFX (dry, after reverb) on the shared cues
sfx = {"move": sfx_paper_move, "tick": sfx_tick, "mark": sfx_marker, "whoosh": sfx_whoosh}
for c in cues["cues"]:
    fn = sfx.get(c["kind"])
    if fn:
        place(fn(), c["t"], pan=0.0)
place(sfx_paper_move(vel=0.12), finale_t)

st = np.stack([mixL, mixR], axis=1)
st *= 0.89 / np.max(np.abs(st))
pcm = (st * 32767).astype(np.int16)
with wave.open("assets/audio/soundtrack_raw.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(f"ok {TOTAL}s finale@{finale_t:.2f}s break@{BREAK:.2f}s perc_in@{PERC_IN:.2f}s")
