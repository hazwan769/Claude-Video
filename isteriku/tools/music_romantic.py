"""Original romantic soundtrack: piano + soft strings, plus the same paper SFX (v6).

Usage (from the project folder):
  python3 tools/music_romantic.py   -> assets/audio/soundtrack_romantic_raw.wav
  then the ffmpeg gain step in README -> assets/audio/soundtrack.wav

Composed in code (no samples, no existing song): E-flat major, 64 BPM, one chord per bar.
The bar grid is shifted so bar 8 lands exactly on "bertemu" (the finale cue in cues.json).
Form: solo piano (bars 0-1) -> strings enter (2-3) -> fuller (4-6) -> build and a breath (7)
-> arrival on "bertemu" (8) -> outro and fade (9-10). Fixed seed: identical on every run.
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
L = {"piano": np.zeros((N, 2)), "strings": np.zeros((N, 2)), "sfx": np.zeros((N, 2))}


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


# --------------------------------- piano -----------------------------------

def piano(note, vel=0.5, ring=3.2):
    """Additive piano: slightly stretched partials, brighter when louder, pedal-like ring."""
    f = midi(note)
    dur = ring + 1.5 * (60 - min(note, 60)) / 24      # low notes ring longer
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    B = 0.00035
    bright = 0.55 + 0.9 * vel
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > 12000:
            break
        amp = (1.0 / k ** 1.25) * (bright ** (k - 1) if k > 1 else 1.0)
        tau = (2.4 if note < 60 else 1.7) / (1 + 0.55 * (k - 1))
        out += amp * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28)) * (0.7 * np.exp(-t / (tau * 0.18)) + 0.3) * np.exp(-t / tau)
    env = (1 - np.exp(-t / 0.003)) * np.minimum(1, (dur - t) / 0.4).clip(0, 1)
    hammer = fft_band(rng.normal(0, 1, n), 600, 3500) * np.exp(-t / 0.005) * 0.03
    return (out * env + hammer) * vel


# -------------------------------- strings ----------------------------------

def strings(notes, dur, vel=0.1, att=1.4, rel=1.6):
    """Soft string section: detuned band-limited saws, slow bow attack, late vibrato."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    vib = 1 + 0.0035 * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6.28)) * np.minimum(1, t / 1.2)
    for note in notes:
        f0 = midi(note)
        for det in (-0.09, 0.0, 0.08):
            f = f0 * 2 ** (det / 12)
            ph = 2 * np.pi * np.cumsum(f * vib) / SR + rng.uniform(0, 6.28)
            for k in range(1, 11):
                if f * k > 7000:
                    break
                out += np.sin(k * ph) * (1.0 / k) * (0.82 ** (k - 1))
    env = (1 - np.exp(-t / (att / 3))) * np.minimum(1, (dur - t) / rel).clip(0, 1)
    return out * env * vel / (3 * max(1, len(notes)))


# ------------------------------ composition --------------------------------
Eb2, F2, G2, Ab2, Bb2, C2 = 39, 41, 43, 44, 46, 36
LH = {  # broken-chord arpeggios, 8 eighth notes per bar
    "Ebmaj7": [39, 46, 51, 55, 62, 55, 51, 46],
    "Cm7": [36, 43, 48, 51, 58, 51, 48, 43],
    "Abmaj7": [44, 51, 56, 60, 67, 60, 56, 51],
    "Bbsus4": [46, 53, 58, 63, 65, 63, 58, 53],
    "Bb": [46, 53, 58, 62, 65, 62, 58, 53],
    "Eb/G": [43, 46, 51, 55, 58, 55, 51, 46],
    "Fm7": [41, 48, 53, 56, 63, 56, 53, 48],
    "Ebadd9": [39, 46, 53, 55, 58, 55, 53, 46],
}
STR = {  # string voicings (cello + upper section)
    "Ebmaj7": [39, 55, 62, 67], "Cm7": [36, 55, 63, 67], "Abmaj7": [44, 60, 63, 67],
    "Bbsus4": [46, 58, 63, 65], "Bb": [46, 58, 62, 65], "Eb/G": [43, 58, 63, 67],
    "Fm7": [41, 56, 60, 63], "Ebadd9": [39, 58, 65, 67],
}
CHORDS = ["Ebmaj7", "Cm7", "Abmaj7", "Bbsus4", "Eb/G", "Abmaj7", "Fm7", "Bbsus4", "Ebadd9", "Abmaj7", "Ebadd9"]
MELODY = {  # bar: [(beat, midi, beats, velocity)]
    0: [(0, 79, 2, .42), (2, 77, 1, .34), (3, 75, 1, .36)],
    1: [(0, 75, 1.5, .4), (1.5, 77, .5, .32), (2, 79, 2, .4)],
    2: [(0, 84, 2, .44), (2, 82, 1, .36), (3, 79, 1, .36)],
    3: [(0, 77, 3, .4), (3, 74, 1, .32)],
    4: [(0, 79, 1.5, .44), (1.5, 80, .5, .34), (2, 82, 2, .44)],
    5: [(0, 84, 1.5, .48), (1.5, 82, .5, .36), (2, 80, 1, .4), (3, 79, 1, .38)],
    6: [(0, 80, 2, .46), (2, 79, 1, .38), (3, 77, 1, .36)],
    7: [(0, 77, 2, .44), (2, 82, 1.4, .5)],                    # then a breath before "bertemu"
    8: [(0, 87, 2, .55), (0, 75, 2, .35), (2, 84, 1, .42), (3, 82, 1, .4)],
    9: [(0, 84, 2, .4), (2, 79, 2, .34)],
    10: [(0, 77, 1, .32), (1, 79, 3, .34)],
}

for b, ch in enumerate(CHORDS):
    if bar_t(b) >= TOTAL:
        break
    # piano left hand: quarters in the first two bars, eighths after; slower into the breath
    for k, note in enumerate(LH[ch if not (b == 3 and k >= 4) else "Bb"]):
        beat = k * 0.5
        if b < 2 and k % 2:
            continue
        if b == 7 and beat >= 2.5:          # breath before the arrival
            continue
        if b == 10 and beat > 2.0:
            continue
        v = (0.30 if k == 0 else 0.2) * (0.85 if b < 2 else 1.0)
        place("piano", piano(note, vel=v), bar_t(b, beat), pan=-0.35 + 0.1 * (k % 4))
    # right-hand melody
    for beat, note, beats, v in MELODY.get(b, []):
        place("piano", piano(note, vel=v, ring=max(2.2, beats * BEAT + 1.2)), bar_t(b, beat), pan=0.18)
    # strings: enter at bar 2, swell into bar 8, fade in the outro
    if b >= 2:
        lvl = {2: .55, 3: .7, 4: .85, 5: .9, 6: .95, 7: 1.1, 8: 1.35, 9: .9, 10: .6}[b]
        dur = BAR + (1.6 if b < 10 else 0.4)
        att = 2.6 if b == 2 else (2.2 if b == 7 else 1.0)
        place("strings", strings(STR[ch], dur, vel=0.16 * lvl, att=att), bar_t(b) - 0.25, pan=0.0)
        if b in (4, 5, 6, 8):   # a high violin line doubling the melody's long notes, very soft
            hi = [n + 12 for _, n, beats, _ in MELODY[b] if beats >= 1.5]
            if hi:
                place("strings", strings(hi[:1], BAR + 0.8, vel=0.06 * lvl, att=1.6), bar_t(b), pan=0.3)
# a soft low string pedal under the opening of scene 3 and the arrival
place("strings", strings([27], 2 * BAR, vel=0.05, att=2.0), bar_t(8) - 0.2)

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
for bus, wet in (("piano", 0.26), ("strings", 0.42)):
    x = L[bus]
    for ch in range(2):
        music[:, ch] += x[:, ch] + wet * conv(x[:, ch], IR[ch])

# gentle fade-in of the very first attack and a long fade at the end
t = np.arange(N) / SR
fade = np.minimum(1, t / 0.04) * np.where(t > 36.8, np.cos(np.clip((t - 36.8) / (TOTAL - 36.8), 0, 1) * np.pi / 2) ** 1.6, 1)
mix = music * fade[:, None] + L["sfx"]
mix *= 0.89 / np.max(np.abs(mix))
pcm = (mix * 32767).astype(np.int16)
with wave.open("assets/audio/soundtrack_romantic_raw.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(f"ok {TOTAL}s bar={BAR:.3f}s bar0@{T0:.2f}s arrival(bar 8)@{bar_t(8):.2f}s strings-in@{bar_t(2):.2f}s")
