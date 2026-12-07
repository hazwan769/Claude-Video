# Original nasyid-style instrumental (synthesized here, no samples, no existing song).
# Maqam Hijaz on D, 84 BPM, maqsum rhythm on a synthesized daf, humming choir pad, ney-like flute melody.
# The melody rests while the speaker talks (TALK window, edit time); the pad and a soft daf stay.
# usage: python3 nasyid.py out.wav TOTAL TALK_START TALK_END
import sys, wave, numpy as np
from scipy.signal import lfilter, fftconvolve, butter, sosfilt

OUT = sys.argv[1]; TOTAL = float(sys.argv[2]); T0 = float(sys.argv[3]); T1 = float(sys.argv[4])
SR = 48000; N = int(SR * (TOTAL + 0.05)); t = np.arange(N) / SR
BPM = 84; BEAT = 60 / BPM; BAR = 4 * BEAT
rng = np.random.default_rng(1207)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def sl(s, d): i0 = max(0, int(s * SR)); return i0, min(N, i0 + int(d * SR))

def biquad_bp(x, f, q):
    w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q)
    b = [al, 0, -al]; a = [1 + al, -2 * np.cos(w), 1 - al]
    return lfilter(b, a, x)
def onepole_lp(x, f):
    a = np.exp(-2 * np.pi * f / SR); return lfilter([1 - a], [1, -a], x)

# ---------------- choir pad ("oo/ah" humming) ----------------
# chord per bar (MIDI). Hijaz on D: D major (I), C minor (vii), G minor (iv), Eb major (bII)
D_ = [50, 57, 62, 66, 69]; Cm = [48, 55, 60, 63, 67]; Gm = [43, 50, 58, 62, 67]; Eb = [51, 55, 58, 63, 67]
PROG = [D_, D_, Cm, D_, Gm, Cm, Eb, D_]
NBARS = int(np.ceil(TOTAL / BAR)) + 1
FORM = [(310, 5), (870, 7), (2250, 9)]  # "oo"-ish formants: warm humming
FORM_AH = [(650, 5), (1080, 7), (2600, 9)]
choir = np.zeros((2, N))
for b in range(NBARS):
    ch = PROG[b % 8]; s = b * BAR - 0.35; d = BAR + 0.9
    i0, i1 = sl(max(0, s), d)
    if i1 <= i0: continue
    tt = t[i0:i1] - max(0, s); L = tt[-1] + 1e-9
    env = np.minimum(1, tt / 0.6) * np.minimum(1, (L - tt) / 0.7)
    for j, m in enumerate(ch):
        for side, det in ((0, -0.004), (1, 0.004)):
            for v in range(2):
                f = hz(m) * (1 + det * (v + 0.5))
                vib = 1 + 0.0045 * np.sin(2 * np.pi * (4.6 + 0.4 * v + 0.2 * j) * tt + rng.uniform(0, 6.3))
                ph = np.cumsum(2 * np.pi * f * vib / SR) + rng.uniform(0, 6.3)
                saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
                src = onepole_lp(saw, 2200)
                fm = FORM if (b // 8) % 2 == 0 else [(a * 0.5 + c * 0.5, q) for (a, q), (c, _) in zip(FORM, FORM_AH)]
                y = sum(biquad_bp(src, f0 * (1 + 0.01 * j), q) * g for (f0, q), g in zip(fm, (1.0, 0.5, 0.18)))
                amp = 0.16 if j == 0 else 0.10
                choir[side, i0:i1] += amp * env * y

# drone (soft D2 + A2 "hum")
drone = np.zeros(N)
for m, a in ((38, 0.10), (45, 0.06)):
    ph = 2 * np.pi * hz(m) * t
    drone += a * (np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph)) * (1 + 0.05 * np.sin(2 * np.pi * 0.11 * t))

# ---------------- ney melody ----------------
# phrases: (midi, beats); 0 = rest. Hijaz on D4: D62 Eb63 F#66 G67 A69 Bb70 C72 D74
P1 = [(69, 1), (70, .5), (69, .5), (67, 1), (66, 1), (67, .5), (66, .5), (63, 1), (62, 2)]
P2 = [(62, .5), (63, .5), (66, 1), (67, 1), (69, 1), (70, 1), (69, .5), (67, .5), (69, 2)]
P3 = [(72, 1), (70, .5), (69, .5), (70, 1), (69, 1), (67, .5), (69, .5), (67, .5), (66, .5), (67, 2)]
P4 = [(66, 1), (67, .5), (66, .5), (63, 1), (66, 1), (63, .5), (62, .5), (62, 3)]
P5 = [(74, 1.5), (72, .5), (70, 1), (69, 1), (70, .5), (72, .5), (70, .5), (69, .5), (67, 2)]
P6 = [(69, 1), (70, .5), (69, .5), (67, .5), (66, .5), (67, 1), (66, .5), (63, .5), (62, 3)]
INTRO = [(0, 1), (69, 2), (67, .5), (66, .5), (63, 2), (62, 2)]  # free intro call over bars 0-1
def place(phrases, bar):
    ev = []; pos = bar * BAR
    for p in phrases:
        for m, b in p:
            ev.append((pos, m, b * BEAT)); pos += b * BEAT
    return ev
talk_bar0 = int(T0 // BAR); back_bar = int(np.ceil((T1 - 0.6) / BAR))
events = place([INTRO], 0)
events += place([P1, P2, P3, P4, P1, P2], 2)          # bars 2..13
events += place([P5, P3, P6, P2, P3, P4], back_bar + 1)  # after the talk
events = [e for e in events if not (T0 - 0.4 < e[0] + e[2] and e[0] < T1 - 0.3) and e[0] < TOTAL - 2.5]
ney = np.zeros(N)
prev = None
for k, (s, m, d) in enumerate(events):
    if m == 0: prev = None; continue
    leg = d + 0.06
    i0, i1 = sl(s, leg + 0.25)
    tt = t[i0:i1] - s
    f_t = np.full_like(tt, hz(m))
    if prev is not None and abs(prev - m) <= 4:  # glide from previous note (ney portamento)
        g = np.clip(tt / 0.07, 0, 1); f_t = hz(prev) * (1 - g) + hz(m) * g
    if d >= 1.4 * BEAT and k % 3 == 0:  # occasional grace turn (upper neighbour) on long notes
        gr = (tt > 0.10) & (tt < 0.18); f_t = np.where(gr, f_t * 2 ** (1 / 12 * (1 if m != 66 else 1)), f_t)
    vdepth = 0.007 * np.clip((tt - 0.25) / 0.5, 0, 1)
    f_t = f_t * (1 + vdepth * np.sin(2 * np.pi * 5.2 * tt))
    ph = np.cumsum(2 * np.pi * f_t / SR)
    tone = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.14 * np.sin(3 * ph) + 0.05 * np.sin(4 * ph)
    breath = biquad_bp(rng.standard_normal(len(tt)), hz(m) * 2, 3) * 0.35 + onepole_lp(rng.standard_normal(len(tt)), 5000) * 0.05
    env = np.minimum(1, tt / 0.07) * np.clip((leg - tt) / 0.12 + 1, 0, 1) * np.where(tt < leg, 1, np.exp(-(tt - leg) / 0.06))
    swell = 0.85 + 0.15 * np.minimum(1, tt / max(d, 0.2))
    ney[i0:i1] += 0.22 * env * swell * (tone + breath * (0.5 + 0.5 * np.exp(-tt / 0.15)))
    prev = m

# ---------------- daf (frame drum with jingles) ----------------
def dum(a):
    n = int(0.6 * SR); tt = np.arange(n) / SR
    f = 62 + 55 * np.exp(-tt / 0.03)
    body = np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt / 0.22)
    thump = onepole_lp(rng.standard_normal(n), 300) * np.exp(-tt / 0.02) * 2
    return a * (body + thump)
def tak(a):
    n = int(0.35 * SR); tt = np.arange(n) / SR
    snap = biquad_bp(rng.standard_normal(n), 2600, 1.2) * np.exp(-tt / 0.018)
    ring = np.sin(2 * np.pi * 410 * tt) * np.exp(-tt / 0.05) * 0.25
    jing = biquad_bp(rng.standard_normal(n), 7500, 0.8) * np.exp(-tt / 0.11) * (1 + 0.5 * np.sin(2 * np.pi * 31 * tt))
    return a * (snap * 0.9 + ring + jing * 0.55)
daf = np.zeros((2, N))
def hit(x, s, pan):
    i0 = int(s * SR); i1 = min(N, i0 + len(x))
    if i1 > i0: daf[0, i0:i1] += x[:i1 - i0] * (1 - pan); daf[1, i0:i1] += x[:i1 - i0] * pan
# maqsum on 8ths: D T . T D . T .   (+ soft ghost taks in later bars)
for b in range(NBARS):
    s0 = b * BAR
    if b < 2: continue
    in_talk = T0 - 0.2 < s0 + BAR and s0 < T1 - 0.6
    lvl = 0.35 if in_talk else (0.6 if b < 4 else 1.0)
    for pos, kind in ((0, 'D'), (1, 'T'), (3, 'T'), (4, 'D'), (6, 'T')):
        if in_talk and kind == 'T': continue
        s = s0 + pos * BEAT / 2 + rng.normal(0, 0.004)
        hit(dum(0.55 * lvl) if kind == 'D' else tak(0.33 * lvl), s, 0.45 if kind == 'D' else 0.58)
    if not in_talk and b >= 4:
        for pos in (5, 7):
            hit(tak(0.10 * lvl), s0 + pos * BEAT / 2 + rng.normal(0, 0.004), 0.62)
# no drums in the last bar: let the final chord ring
last_bar_t = (int(TOTAL // BAR)) * BAR

# ---------------- mix + reverb ----------------
dry = choir * 0.9 + np.vstack([drone, drone]) * 0.3
dry[0] += ney * 0.85; dry[1] += ney * 1.0
ir_n = int(2.8 * SR); it = np.arange(ir_n) / SR
wet = np.zeros_like(dry)
for c in range(2):
    ir = onepole_lp(rng.standard_normal(ir_n), 4500) * np.exp(-it / 0.75); ir[:int(0.025 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum())
    wet[c] = fftconvolve(dry[c] + 0.35 * daf[c], ir)[:N]
mix = dry * 0.62 + wet * 0.5 + daf * 0.9
# tidy the low end (rumble below 55 Hz) and soften the 150-300 Hz mud a little; ducking happens in the final voice mix
hp = butter(2, 55, 'highpass', fs=SR, output='sos'); mix = np.array([sosfilt(hp, c) for c in mix])
lo = butter(2, 260, 'lowpass', fs=SR, output='sos'); mix = mix - 0.25 * np.array([sosfilt(lo, c) for c in mix])
fade = np.minimum(1, t / 1.2) * np.clip((TOTAL - t) / 2.2, 0, 1)
mix *= fade
mix /= np.abs(mix).max() / 0.8
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix.T * 32767).astype(np.int16).tobytes()); w.close()
print("written", OUT, round(TOTAL, 2), "s; melody notes:", len(events), "talk bars", talk_bar0, "->", back_bar)
