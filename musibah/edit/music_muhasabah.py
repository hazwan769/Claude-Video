# v2 (phone-audible): pad and piano one octave up, no sub drone, high-pass 150 Hz, brighter, louder; duck 5 dB.
# Original reflective underscore for "3 Peringkat Musibah" (synthesized here, no samples).
# D minor, slow: warm low drone + dark pad (Dm9 - Bbmaj7 - Gm7 - Asus4 ...), sparse soft "felt piano" notes falling
# like a sigh, long reverb. The piano rests during "kita sama-sama muhasabah diri ... peringkat yang mana" to leave space.
# Then it is ducked under the voice (edit-timeline voice rebuilt from the EDL) so it breathes in the pauses.
# usage: python3 music_muhasabah.py voice_clean.wav out.wav
import sys, wave, numpy as np
from edl import SEGS, TOTAL, e

VOICE, OUT = sys.argv[1], sys.argv[2]
SR = 48000; DUR = TOTAL; N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(313)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---- pad + drone ----
CH = [[38, 50, 57, 64, 65], [34, 50, 53, 57, 62], [43, 50, 55, 58, 65], [45, 52, 57, 62, 64],
      [38, 50, 57, 60, 65], [34, 46, 53, 57, 62], [43, 50, 55, 58, 62], [38, 50, 57, 62, 65]]
L = DUR / len(CH)
pad = np.zeros((2, N))
for k, notes in enumerate(CH):
    s = k * L - 1.2; en = (k + 1) * L + 2.4
    i0 = max(0, int(s * SR)); i1 = min(N, int(en * SR)); tt = t[i0:i1] - s
    env = np.minimum(1, tt / 3.2) * np.minimum(1, np.maximum(0, (en - s - tt)) / 3.4)
    for j, m in enumerate(notes):
        f = hz(m + 12); amp = 0.05 if j == 0 else 0.06
        for ch, det in enumerate((-0.0018, 0.0018)):
            ph = 2 * np.pi * f * (1 + det) * tt + rng.uniform(0, 6.28)
            w = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph)
            pad[ch, i0:i1] += amp * env * (1 + 0.07 * np.sin(2 * np.pi * 0.11 * tt + j)) * w
drone = 0.0 * np.sin(2 * np.pi * hz(26) * t) * np.minimum(1, t / 6) * (1 + 0.15 * np.sin(2 * np.pi * 0.05 * t))
pad += drone

# ---- soft piano ----
def piano(m, dur=5.0, vel=0.06):
    n = int(dur * SR); tt = np.arange(n) / SR; f = hz(m)
    y = np.zeros(n)
    for p, (a, dec) in enumerate([(1.0, 1.8), (0.35, 0.9), (0.15, 0.5), (0.06, 0.3)], start=1):
        y += a * np.sin(2 * np.pi * f * p * (1 + 0.0004 * p * p) * tt) * np.exp(-tt / dec)
    return vel * y * np.minimum(1, tt / 0.008)
MOTIFS = [[81, 77, 76, 74], [74, 76, 77, 76], [81, 79, 77, 76, 74], [69, 72, 74]]
rest = (e(63.66) - 0.5, e(68.84) + 0.3)          # space for "muhasabah diri ... peringkat yang mana"
mel = np.zeros((2, N)); tm = 3.0; k = 0
while tm < DUR - 5:
    for j, m in enumerate(MOTIFS[k % len(MOTIFS)]):
        nt = tm + j * 1.45 + rng.uniform(-0.08, 0.08)
        if rest[0] < nt < rest[1] or nt > DUR - 5: continue
        y = piano(m, vel=0.10 if j else 0.12); i0 = int(nt * SR); i1 = min(N, i0 + len(y))
        pan = 0.4 + 0.2 * ((j * 3 + k) % 3) / 2
        mel[0, i0:i1] += y[: i1 - i0] * (1 - pan); mel[1, i0:i1] += y[: i1 - i0] * pan
    tm += 10.8; k += 1
y = piano(74, dur=6, vel=0.12); i0 = int((DUR - 5.5) * SR); i1 = min(N, i0 + len(y))   # closing D
mel[:, i0:i1] += y[: i1 - i0] * 0.5

dry = pad + mel
# ---- long, dark reverb ----
def conv(x, h):
    n = len(x) + len(h) - 1; nf = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(h, nf), nf)[: len(x)]
ir_t = np.arange(int(4.2 * SR)) / SR; wet = np.zeros_like(dry)
for ch in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 1.25); ir[: int(0.04 * SR)] = 0
    nf = 1 << int(np.ceil(np.log2(len(ir)))); fr = np.fft.rfftfreq(nf, 1 / SR)
    ir = np.fft.irfft(np.fft.rfft(ir, nf) / np.sqrt(1 + (fr / 4500) ** 2), nf)[: len(ir)]
    wet[ch] = conv(dry[ch], ir / np.sqrt((ir ** 2).sum()))
mix = 0.5 * dry + 0.7 * wet
nf = 1 << int(np.ceil(np.log2(N))); fr = np.fft.rfftfreq(nf, 1 / SR)
g = 1 / np.sqrt(1 + (fr / 6000) ** 4) * np.sqrt(1 / (1 + (150 / np.maximum(fr, 1)) ** 4))   # soft top, high-pass 150 Hz for phone speakers
mix = np.array([np.fft.irfft(np.fft.rfft(c, nf) * g, nf)[:N] for c in mix])
mix *= np.minimum(1, t / 2.5) * np.minimum(1, (DUR - t) / 3.0)

# ---- duck under the voice on the edit timeline ----
w = wave.open(VOICE); vs = w.getframerate()
v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
if vs != SR: raise SystemExit("voice must be 48 kHz")
ve = np.zeros(N)
for es, ss, d in SEGS:
    a = v[int(ss * SR): int((ss + d) * SR)]; i0 = int(es * SR); ve[i0: i0 + len(a)] = a[: N - i0]
hop = int(0.02 * SR); fr_db = 20 * np.log10(np.sqrt(np.add.reduceat(ve[: N // hop * hop] ** 2, np.arange(0, N // hop * hop, hop)) / hop) + 1e-9)
act = (fr_db > -32).astype(float); gain = np.ones_like(act); cur = 1.0
for i, a_ in enumerate(act):                       # attack 80 ms, release 700 ms, duck 5 dB
    tgt = 0.56 if a_ else 1.0; c = 0.02 / (0.08 if tgt < cur else 0.7); cur += (tgt - cur) * min(1, c); gain[i] = cur
mix *= np.interp(t, np.arange(len(gain)) * 0.02, gain)
mix /= np.abs(mix).max() / 0.6
o = wave.open(OUT, 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((mix.T * 32767).astype(np.int16).tobytes()); o.close()
print("music", round(DUR, 2), "s, piano rest", [round(x, 2) for x in rest])
