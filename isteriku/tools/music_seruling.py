"""Original romantic soundtrack: bamboo flute (seruling) lead over soft pad and plucked harp,
plus the same paper SFX (v7).

Usage (from the project folder):
  python3 tools/music_seruling.py   -> assets/audio/soundtrack_seruling_raw.wav
  then the ffmpeg gain step in README -> assets/audio/soundtrack.wav

Composed in code (no samples, no existing song): E minor (longing) resolving to G major on
"bertemu", 64 BPM, one chord per bar. Bar 8 lands exactly on the finale cue in cues.json.
Form: flute + harp (bars 0-1) -> pad enters (2) -> fuller (4-6) -> build and a breath (7)
-> arrival in G major (8) -> outro and fade (9-10). Fixed seed: identical on every run.
"""
import json
import wave
import numpy as np

SR = 48000
BPM = 64.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT                      # 3.75 s
rng = np.random.default_rng(1406)

cues = json.load(open("cues.json"))
TOTAL = float(cues["total"])
N = int(TOTAL * SR)
FINALE = [c["t"] for c in cues["cues"] if c["kind"] == "finale"][0]
T0 = FINALE - 8 * BAR               # bar 0 downbeat, so bar 8 = "bertemu"
L = {k: np.zeros((N, 2)) for k in ("flute", "harp", "pad", "sfx")}


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def bar_t(b, beat=0.0):
    return T0 + b * BAR + beat * BEAT


def place(bus, buf, t, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N or i + len(buf) <= 0:
        return
    s0 = max(0, -i)
    j = min(N, i + len(buf))
    seg = buf[s0: s0 + (j - max(i, 0))] * gain
    L[bus][max(i, 0):j, 0] += seg * np.sqrt(0.5 * (1 - pan))
    L[bus][max(i, 0):j, 1] += seg * np.sqrt(0.5 * (1 + pan))


def fft_band(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))


# --------------------------------- flute -----------------------------------

def flute(note, dur, vel=0.5, scoop=0.0, fall=False, vib=1.0, swell=0.0):
    """Breathy bamboo flute: soft harmonics + narrow-band breath noise riding on the tone,
    a breathy 'chiff' at the attack, delayed vibrato, optional scoop up into the note and
    a small pitch fall at a phrase end."""
    rel = 0.16
    n = int((dur + rel) * SR)
    t = np.arange(n) / SR
    f0 = midi(note)
    semis = -scoop * np.exp(-t / 0.055)                       # scoop up into pitch
    if fall:
        semis += -0.45 * np.clip((t - dur + 0.12) / 0.28, 0, 1) ** 2
    vdepth = 0.0075 * vib * np.clip((t - 0.28) / 0.45, 0, 1)  # vibrato arrives late
    vrate = 5.1 + 0.25 * np.sin(2 * np.pi * 0.37 * t + rng.uniform(0, 6.28))
    vphase = 2 * np.pi * np.cumsum(vrate) / SR
    f = f0 * 2 ** (semis / 12) * (1 + vdepth * np.sin(vphase))
    ph = 2 * np.pi * np.cumsum(f) / SR
    att = np.minimum(1, t / 0.075) ** 1.4
    relenv = np.clip((dur + rel - t) / rel, 0, 1)
    body = 1 + swell * np.sin(np.pi * np.clip(t / max(dur, 0.1), 0, 1))   # breath swell on long notes
    trem = 1 + 0.06 * vib * np.clip((t - 0.28) / 0.45, 0, 1) * np.sin(vphase)
    amp = att * relenv * body * trem
    b = 0.6 + 0.5 * vel
    tone = (np.sin(ph) + 0.20 * b * np.sin(2 * ph + 0.4) + 0.10 * b * b * np.sin(3 * ph + 1.1)
            + 0.035 * np.sin(4 * ph) + 0.015 * np.sin(5 * ph))
    # breath: noise band-passed around the fundamental and the 2nd harmonic, plus a little air
    X = np.fft.rfft(rng.normal(0, 1, n))
    fr = np.fft.rfftfreq(n, 1 / SR)
    m = np.exp(-((fr - f0) / 55) ** 2) + 0.5 * np.exp(-((fr - 2 * f0) / 90) ** 2)
    breath = np.fft.irfft(X * m, n)
    breath /= np.std(breath) + 1e-9
    air = fft_band(rng.normal(0, 1, n), 1800, 7500)
    air /= np.std(air) + 1e-9
    chiff = np.exp(-t / 0.035) * 0.35
    out = tone * amp + breath * amp * 0.20 + air * (amp * 0.025 + chiff * 0.6 * np.minimum(1, t / 0.006))
    return out * vel * 0.5


# ---------------------------------- harp ------------------------------------

def harp(note, vel=0.3, ring=3.0):
    """Soft plucked harp / nylon string: harmonic partials, upper ones die fast."""
    f = midi(note)
    n = int(ring * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for k in range(1, 11):
        if f * k > 9000:
            break
        a = abs(np.sin(np.pi * k * 0.22)) / k ** 1.3
        out += a * np.sin(2 * np.pi * f * k * (1 + 0.0002 * k) * t + rng.uniform(0, 6.28)) * np.exp(-t * (0.9 + 1.4 * k ** 1.15))
    env = (1 - np.exp(-t / 0.004)) * np.clip((ring - t) / 0.3, 0, 1)
    return out * env * vel


# ----------------------------------- pad ------------------------------------

def pad(notes, dur, vel=0.1, att=2.0, rel=1.8):
    """Warm dark pad (soft strings far back): detuned, low-passed, slow bow."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for note in notes:
        f0 = midi(note)
        for det in (-0.07, 0.06):
            f = f0 * 2 ** (det / 12) * (1 + 0.002 * np.sin(2 * np.pi * 4.6 * t + rng.uniform(0, 6.28)))
            ph = 2 * np.pi * np.cumsum(f) / SR + rng.uniform(0, 6.28)
            for k in range(1, 7):
                if f0 * k > 3000:
                    break
                out += np.sin(k * ph) * (0.6 ** (k - 1)) / k
    env = (1 - np.exp(-t / (att / 3))) * np.clip((dur - t) / rel, 0, 1)
    return out * env * vel / (2 * max(1, len(notes)))


# ------------------------------ composition --------------------------------
# E minor (rindu) -> D major dominant -> G major on "bertemu"
CHORDS = ["Em9", "Cmaj7", "Am7", "Bsus", "Em", "Cmaj7", "Am7", "Dsus", "Gadd9", "Cmaj7", "Gadd9"]
ARP = {  # harp: 8 eighths per bar
    "Em9": [40, 47, 52, 54, 55, 59, 55, 54], "Cmaj7": [36, 43, 48, 52, 55, 59, 55, 52],
    "Am7": [33, 40, 45, 48, 52, 55, 52, 48], "Bsus": [35, 42, 47, 52, 54, 51, 47, 42],
    "Em": [40, 47, 52, 55, 59, 55, 52, 47], "Dsus": [38, 45, 50, 55, 57, 54, 50, 45],
    "Gadd9": [43, 50, 55, 57, 59, 62, 59, 57],
}
PAD = {
    "Em9": [40, 55, 59, 66], "Cmaj7": [36, 55, 59, 64], "Am7": [33, 55, 60, 64],
    "Bsus": [35, 54, 59, 63], "Em": [40, 55, 59, 64], "Dsus": [38, 55, 57, 62],
    "Gadd9": [43, 55, 59, 62, 69],
}
# bar: [(beat, midi, beats, vel, scoop_semitones, grace_from)]
MEL = {
    0: [(0.5, 71, .5, .38, 0, None), (1, 76, 2, .46, 0, 78), (3, 74, .5, .38, 0, None), (3.5, 76, .5, .4, 0, None)],
    1: [(0, 79, 1.5, .48, .6, None), (1.5, 78, .5, .4, 0, None), (2, 76, 1.8, .44, 0, None)],
    2: [(0, 72, 1, .4, 0, None), (1, 76, 1, .44, 0, None), (2, 81, 2, .5, 0, 83)],
    3: [(0, 79, 1, .46, 0, None), (1, 78, 2.3, .46, .5, None), (3.5, 75, .5, .4, 0, None)],
    4: [(0, 76, 1.5, .48, 0, None), (1.5, 79, .5, .44, 0, None), (2, 83, 2, .54, .8, None)],
    5: [(0, 84, 1, .54, 0, 86), (1, 83, 1, .5, 0, None), (2, 79, 1, .46, 0, None), (3, 81, 1, .48, 0, None)],
    6: [(0, 81, 1.5, .5, 0, None), (1.5, 79, .5, .44, 0, None), (2, 76, 1, .44, 0, None), (3, 74, .9, .42, 0, None)],
    7: [(0, 78, 2, .5, .5, None), (2, 81, 1.3, .54, 0, None)],                 # breath before "bertemu"
    8: [(0, 86, 2.5, .62, 1.0, None), (2.5, 83, .5, .5, 0, None), (3, 81, 1, .5, 0, None)],
    9: [(0, 79, 2, .5, 0, 81), (2, 76, 1, .44, 0, None), (3, 74, 1, .42, 0, None)],
    10: [(0, 79, 3.6, .46, .4, None)],
}
LAST = {(0, 3.5), (1, 2), (3, 3.5), (6, 3), (7, 2), (9, 3), (10, 0)}   # phrase ends: small fall

for b, ch in enumerate(CHORDS):
    if bar_t(b) >= TOTAL:
        break
    # harp: sparse in bars 0-1 (quarters), eighths after, thinned for the breath and the end
    for k, note in enumerate(ARP[ch]):
        beat = k * 0.5
        if b < 2 and k % 2:
            continue
        if b == 7 and beat >= 2.5:
            continue
        if b == 10 and beat > 2.0:
            continue
        v = (0.38 if k == 0 else 0.24) * (0.85 if b < 2 else 1.0) * (1.15 if b == 8 else 1.0)
        place("harp", harp(note, vel=v, ring=3.2 if k == 0 else 2.2), bar_t(b, beat), pan=-0.4 + 0.12 * (k % 4))
    # pad: enters at bar 2, swells to bar 8
    if b >= 2:
        lvl = {2: .5, 3: .65, 4: .75, 5: .8, 6: .85, 7: 1.0, 8: 1.25, 9: .85, 10: .6}[b]
        notes = PAD[ch] if not (b == 3) else [35, 54, 59, 63]
        place("pad", pad(notes, BAR + (1.8 if b < 10 else 0.4), vel=0.28 * lvl, att=2.8 if b == 2 else 1.4),
              bar_t(b) - 0.3, pan=0.05)
    # flute melody
    for beat, note, beats, v, scoop, grace in MEL.get(b, []):
        t0 = bar_t(b, beat)
        d = beats * BEAT * 0.96
        if grace:
            place("flute", flute(grace, 0.09, vel=v * 0.75, vib=0), t0 - 0.07, pan=0.1)
        place("flute", flute(note, d, vel=v, scoop=scoop, fall=(b, beat) in LAST,
                             vib=1.0 if d > 0.5 else 0.3, swell=0.12 if d > 1.2 else 0.0), t0, pan=0.1)
# soft low pedal under the arrival
place("pad", pad([31], 2 * BAR, vel=0.06, att=2.0), bar_t(8) - 0.3)

# ---------------------------------- SFX ------------------------------------

def sfx_paper_move(vel=0.18):
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 700, 6000)
    env = np.sin(np.pi * np.minimum(1, t / 0.28)) ** 1.5 * np.exp(-t / 0.2)
    return s * env * (1 + 0.5 * fft_band(rng.normal(0, 1, n), 30, 120)) * vel


def sfx_tick(vel=0.14):
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    return fft_band(rng.normal(0, 1, n), 2000, 7000) * np.exp(-t / 0.004) * vel


def sfx_marker(vel=0.06, dur=0.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 2500, 9000) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t))
    return s * np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.08).clip(0, 1) * vel


def sfx_whoosh(vel=0.16, dur=0.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = fft_band(rng.normal(0, 1, n), 400, 5000)
    return s * (t / dur) ** 1.5 * np.exp(-((t - dur * 0.75) / (dur * 0.25)) ** 2) * vel


sfx = {"move": sfx_paper_move, "tick": sfx_tick, "mark": sfx_marker, "whoosh": sfx_whoosh}
for c in cues["cues"]:
    fn = sfx.get(c["kind"])
    if fn:
        place("sfx", fn(), c["t"])

# ---------------------------------- mix ------------------------------------

def conv(x, h):
    Ln = len(x) + len(h) - 1
    nfft = 1 << int(np.ceil(np.log2(Ln)))
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[: len(x)]


def hall(seconds=2.6, tau=0.62, seed=3):
    r = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    irs = []
    for _ in range(2):
        ir = fft_band(r.normal(0, 1, n) * np.exp(-t / tau), 180, 5500)
        ir[: int(0.018 * SR)] = 0            # pre-delay
        irs.append(ir / np.sqrt(np.sum(ir ** 2)))
    return irs


IR = hall()
music = np.zeros((N, 2))
for bus, wet in (("flute", 0.34), ("harp", 0.28), ("pad", 0.5)):
    x = L[bus]
    for ch in range(2):
        music[:, ch] += x[:, ch] + wet * conv(x[:, ch], IR[ch])

# gentle fade-in of the very first attack and a long fade at the end
t = np.arange(N) / SR
fade = np.minimum(1, t / 0.04) * np.where(t > 36.8, np.cos(np.clip((t - 36.8) / (TOTAL - 36.8), 0, 1) * np.pi / 2) ** 1.6, 1)
mix = music * fade[:, None] + L["sfx"]
mix *= 0.89 / np.max(np.abs(mix))
pcm = (mix * 32767).astype(np.int16)
with wave.open("assets/audio/soundtrack_seruling_raw.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
for k in ("flute", "harp", "pad"):
    print(k, "rms dB", round(20 * np.log10(np.sqrt(np.mean(L[k] ** 2)) + 1e-12), 1))
print(f"ok {TOTAL}s bar={BAR:.3f}s bar0@{T0:.2f}s arrival(bar 8)@{bar_t(8):.2f}s pad-in@{bar_t(2):.2f}s")
