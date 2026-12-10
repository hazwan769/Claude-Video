# Generates index.html for the "Terima Ujian" edit (HyperFrames).
# All times below are SOURCE times (original recording). E() maps them to EDIT time after the approved cuts.
# Usage: python3 build_comp.py index.html [voice_clean.wav]   (the wav snaps word times to real speech onsets)
import sys, html, json, wave
import numpy as np

OUT = sys.argv[1]
AUDIO = sys.argv[2] if len(sys.argv) > 2 else None

# ---------------- cuts (approved: C1, C3, C4; C2 kept) ----------------
KEEP = [(0.00, 22.60), (23.06, 33.36), (33.60, 74.40)]
def E(src):
    acc = 0.0
    for a, b in KEEP:
        if src < a: return acc
        if src <= b: return acc + (src - a)
        acc += b - a
    return acc
TOTAL = E(KEEP[-1][1])

# punch-in changes (source times at quiet points) -> scale per stretch
PUNCH = [(0.00, 1.00), (12.00, 1.12), (23.06, 1.00), (33.60, 1.12), (41.05, 1.00), (56.61, 1.12), (67.47, 1.00)]
def scale_at(src):
    s = 1.0
    for t, sc in PUNCH:
        if src >= t: s = sc
    return s

# video segments = cut segments split at punch points
bounds = sorted(set([t for t, _ in PUNCH] + [x for k in KEEP for x in k]))
SEGS = []
for a, b in KEEP:
    pts = [a] + [t for t in bounds if a < t < b] + [b]
    for s, e in zip(pts, pts[1:]):
        SEGS.append((E(s), s, e - s, scale_at(s)))

# ---------------- onset snapping (Whisper word times drift ~0.1-0.3 s here) ----------------
RMS = None
if AUDIO:
    w = wave.open(AUDIO); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    h = int(sr * 0.01)
    RMS = 20 * np.log10(np.sqrt(np.array([np.mean(a[i:i + h] ** 2) for i in range(0, len(a) - h, h)])) + 1e-9)
def snap(t):
    """Move a word start to the nearest rising speech onset in [t-0.10, t+0.35] s."""
    if RMS is None: return t
    i0, i1 = max(6, int((t - 0.10) * 100)), min(len(RMS) - 1, int((t + 0.35) * 100))
    for i in range(i0, i1):
        if RMS[i] > -24 and RMS[i - 6:i].min() < RMS[i] - 9:
            return i / 100
    return t
def S(src): return round(E(snap(src)), 2)          # snapped edit time
def R(src): return round(E(src), 2)                 # raw edit time (for exits / non-word moments)

# ---------------- captions (speaker's own words; [x] = highlight) ----------------
# (start, [line | (time, line)]) in SOURCE time
CAPS = [
 (0.00, ["ASSALAMUALAIKUM"]),
 (1.14, ["HARI NI SAYA BERADA", (1.78, "DI [QUBA']")]),
 (2.40, ["DAN ALHAMDULILLAH", (3.00, "SEMUA RAMAI ORANG")]),
 (3.90, ["SEBAB NI", (4.80, "[UMRAH MUSIM SEJUK]")]),
 (6.40, ["OK, HARI NI", (7.36, "SAYA NAK KONGSIKAN")]),
 (7.92, ["BAHAWA", (8.46, "PANDUAN ULAMA")]),
 (9.36, ["ORANG-ORANG SOLEH"]),
 (10.22, ["APABILA MENERIMA", (11.48, "[UJIAN] DARIPADA ALLAH")]),
 (12.24, ["YANG [PERTAMA]", (12.62, "KEMBALI PADA ALLAH")]),
 (13.64, ["SEBAB APA?", (14.02, "INGAT KATA KUNCI NI")]),
 (15.38, ["[SKEMA JAWAPAN]", (16.46, "DARIPADA PEMBUAT SOALAN")]),
 (17.60, ["DI SEKOLAH", (18.18, "KITA DIUJI")]),
 (18.94, ["DI SEKOLAH,", (19.82, "DI UNIVERSITI"), (21.10, "KITA DIUJI")]),
 (21.76, ["JADI"]),
 (22.86, ["UJIAN KITA,", (23.84, "EXAM KITA")]),
 (24.32, ["[SKEMA JAWAPAN]", (25.10, "DARIPADA CIKGU, BETUL?")]),
 (26.00, ["SO SEMAKIN", (26.68, "KITA NAK DAPAT")]),
 (27.66, ["SKEMA JAWAPAN,", (29.22, "HINT-HINT JAWAPAN TU")]),
 (30.20, ["MESTI KENA", (31.00, "[DEKAT] DENGAN CIKGU")]),
 (31.62, ["DENGAN ALLAH,", (32.20, "SKEMA")]),
 (33.58, ["UJIAN HIDUP KITA,", (34.70, "SKEMA JAWAPAN")]),
 (35.36, ["YANG ADA", (35.56, "DENGAN [ALLAH]")]),
 (36.14, ["MAKA NAK DAPAT", (36.86, "JAWAPAN HIDUP KITA")]),
 (38.16, ["UJIAN KITA NI,", (39.06, "JAWAPAN NI")]),
 (39.48, ["HANYA", (39.56, "PADA [ALLAH]")]),
 (40.04, ["[DEKATLAH]", (40.36, "DENGAN ALLAH")]),
 (40.96, ["YANG [KEDUA]", (41.50, "JANGAN KITA")]),
 (42.52, ["[SEBAR UMUMKAN]"]),
 (43.42, ["“AKU DIUJI,", (44.20, "AKU TAK CUKUP DUIT"), (45.14, "SEMUA NI”")]),
 (45.60, ["SEBAB APA?", (46.62, "APABILA KITA DIUJI")]),
 (47.72, ["DAN KITA", (48.04, "[SEBAR UMUMKAN],")]),
 (48.98, ["KITA BERITAHU", (49.46, "ORANG LAIN")]),
 (49.90, ["ADA [DUA]", (50.98, "KEMUNGKINAN")]),
 (51.54, ["YANG PERTAMA,", (52.34, "SAHABAT KITA [SEDIH]")]),
 (53.32, ["SEBAB", (53.56, "TAK BOLEH NAK BANTU")]),
 (54.50, ["YANG KEDUA,", (55.24, "MUSUH KITA [GEMBIRA]")]),
 (56.36, ["DAN YANG [KETIGA]", (57.54, "IALAH,")]),
 (58.14, ["KALAU KITA ADA", (59.46, "ORANG YANG KITA"), (60.54, "BOLEH [PERCAYAI]")]),
 (61.42, ["ADA ORANG YANG", (62.58, "BOLEH [MENENANGKAN]")]),
 (63.38, ["HATI KITA", (63.90, "DENGAN NASIHAT DIA,")]),
 (64.76, ["MAKA ORANG ITU", (65.90, "YANG KITA BOLEH"), (66.66, "AMBIL [NASIHAT]")]),
 (67.26, ["OK, INGAT", (68.46, "[TIGA NASIHAT] NI")]),
 (69.56, ["PANDUAN NI,", (70.60, "APABILA KITA"), (71.20, "MENERIMA UJIAN")]),
 (72.12, ["ASSALAMUALAIKUM", (72.84, "WARAHMATULLAHI"), (73.36, "WABARAKATUH")]),
]

def rich(t):
    out, i = [], 0
    while i < len(t):
        if t[i] == "[":
            j = t.index("]", i); out.append(f'<span class="hl">{html.escape(t[i+1:j])}</span>'); i = j + 1
        else:
            j = i
            while j < len(t) and t[j] != "[": j += 1
            out.append(html.escape(t[i:j])); i = j
    return "".join(out)

caps_html, A = [], []   # A = animation lines
cap_starts = [S(c[0]) if c[0] > 0 else 0.0 for c in CAPS]
for k, (s, lines) in enumerate(CAPS):
    st = cap_starts[k]
    en = cap_starts[k + 1] if k + 1 < len(CAPS) else TOTAL
    inner = ""
    for j, ln in enumerate(lines):
        t, txt = (s, ln) if isinstance(ln, str) else ln
        tt = st if t == s else max(st, S(t))
        inner += f'<div class="ln l{j}">{rich(txt)}</div>'
        A.append(f'tl.fromTo("#c{k} .l{j}", {{scale: 0.7, y: 18, opacity: 0}}, {{scale: 1, y: 0, opacity: 1, duration: 0.2, ease: "back.out(2.4)"}}, {tt:.2f});')
    caps_html.append(f'<div id="c{k}" class="clip cap" data-layout-allow-safe-zone data-layout-allow-on-face data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="1"><div class="cap-in">{inner}</div></div>')

# ---------------- reusable toy pieces ----------------
def pawn(pid, cls, x, y, c, hl, sh, extra="", scale=1.0):
    return f'''<div id="{pid}" class="pawn {cls}" style="left:{x}px;top:{y}px;--c:{c};--hl:{hl};--sh:{sh};transform:scale({scale})">
  <div class="pshadow"></div><div class="arm al"></div><div class="arm ar"></div><div class="body">{extra}</div>
  <div class="head"><div class="eye el"></div><div class="eye er"></div><div class="cheek ckl"></div><div class="cheek ckr"></div>
  <div class="mouth smile"></div><div class="mouth sad"></div><div class="mouth grin"></div></div>
</div>'''

def coin(cid, n, c, hl, sh, size, x, y):
    return f'<div id="{cid}" class="coin" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;font-size:{int(size*0.62)}px;--c:{c};--hl:{hl};--sh:{sh}"><span>{n}</span></div>'

MINT = ("#7FD9B4", "#D9FFF0", "#3FA884"); CORAL = ("#FF8E7E", "#FFE0D8", "#D9594B"); BUTTER = ("#FFD45C", "#FFF6CF", "#E0A520")
SKY = ("#8EC8FF", "#E6F4FF", "#4F8FD6"); LILAC = ("#B9A4FF", "#F0EAFF", "#7D63D6"); PEACH = ("#FFB48A", "#FFEADB", "#E07F4F")
PLUM = ("#8C76C2", "#D9CFF5", "#5A4690"); GREY = ("#C9C3D6", "#F4F2F8", "#9A92AD")

BUBBLE_SVG = '''<svg viewBox="0 0 380 190" class="svgfill"><defs><radialGradient id="bg{i}" cx="35%" cy="28%" r="80%"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.6" stop-color="#F4F0FA"/><stop offset="1" stop-color="#D9D2E8"/></radialGradient></defs>
<path d="M40 10 H340 Q370 10 370 40 V120 Q370 150 340 150 H120 L70 185 L82 150 H40 Q10 150 10 120 V40 Q10 10 40 10 Z" fill="url(#bg{i})"/>
<ellipse cx="110" cy="38" rx="70" ry="12" fill="#fff" opacity="0.8"/></svg>'''

HEART_SVG = '''<svg viewBox="0 0 200 180" class="svgfill"><defs><radialGradient id="hg" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FFD6DE"/><stop offset="0.45" stop-color="#FF7A93"/><stop offset="1" stop-color="#D9405F"/></radialGradient></defs>
<path d="M100 172 C 40 128 8 96 8 58 C 8 28 32 8 58 8 C 78 8 92 20 100 34 C 108 20 122 8 142 8 C 168 8 192 28 192 58 C 192 96 160 128 100 172 Z" fill="url(#hg)"/>
<ellipse cx="58" cy="44" rx="24" ry="14" fill="#fff" opacity="0.75" transform="rotate(-25 58 44)"/></svg>'''

PIN_SVG = '''<svg viewBox="0 0 80 100" class="svgfill"><defs><radialGradient id="pg" cx="35%" cy="28%" r="75%"><stop offset="0" stop-color="#FFE0D8"/><stop offset="0.5" stop-color="#FF7E6B"/><stop offset="1" stop-color="#D9473A"/></radialGradient></defs>
<path d="M40 96 C 26 72 6 56 6 36 C 6 16 22 4 40 4 C 58 4 74 16 74 36 C 74 56 54 72 40 96 Z" fill="url(#pg)"/><circle cx="40" cy="36" r="13" fill="#FFF6EE"/><ellipse cx="26" cy="20" rx="9" ry="5" fill="#fff" opacity="0.7" transform="rotate(-30 26 20)"/></svg>'''

# ---------------- scene markup ----------------
# Stage A: tip 1 (exam analogy), Stage B: tips 2, 3 and recap. Stage box: 980 x 660 at (50, 140).
crowd_pos = [(470, 330), (585, 300), (700, 315), (815, 300), (520, 430), (650, 440), (780, 430)]
crowd_col = [PEACH, MINT, LILAC, BUTTER, GREY, CORAL, SKY]
crowd = "".join(pawn(f"cr{i}", "blur", x, y, *crowd_col[i], scale=0.62) for i, (x, y) in enumerate(crowd_pos))
minis = "".join(f'<div id="mb{i}" class="mini"></div>' for i in range(len(crowd_pos)))

STAGE_A = f'''
<div id="stageA" class="clip stage" data-start="{R(12.0):.2f}" data-duration="{R(31.95)-R(12.0):.2f}" data-track-index="2" data-layout-allow-on-face>
  <div class="floor"></div>
  {coin("coin1", "1", *MINT, 220, 380, 150)}
  <div id="biglab1" class="biglab">KEMBALI PADA ALLAH</div>
  <div id="hdr1" class="pill hdr">KEMBALI PADA ALLAH</div>
  <div id="paper" class="paper"><div class="phead"><span id="ph1">SEKOLAH</span><span id="ph2">UNIVERSITI</span></div>
    <div class="pline"></div><div class="pline s"></div><div class="pline"></div><div class="pans">?</div></div>
  <div id="desk" class="desk"><div class="dtop"></div><div class="dfront"></div><div class="dshadow"></div></div>
  {pawn("teacher", "", 818, 262, *LILAC, extra="", scale=1.0)}
  <div id="folder" class="folder"><div class="ftab"></div><div id="check" class="check">&#10003;</div><div id="flid" class="flid"><span>SKEMA<br>JAWAPAN</span></div></div>
  <div id="glowA" class="glow" style="left:610px;top:330px"></div>
  {pawn("student", "", 300, 410, *SKY)}
</div>'''

STAGE_B = f'''
<div id="stageB" class="clip stage" data-start="{R(40.96):.2f}" data-duration="{R(72.50)-R(40.96):.2f}" data-track-index="2" data-layout-allow-on-face>
  <div class="floor"></div>
  {coin("coin2", "2", *CORAL, 220, 380, 150)}
  <div id="biglab2" class="biglab">JANGAN SEBAR UMUMKAN</div>
  <div id="hdr2" class="pill hdr">JANGAN SEBAR UMUMKAN</div>
  <div id="sc2">
    {crowd}
    {pawn("aku", "", 150, 410, *SKY)}
    <div id="bub" class="bubble">{BUBBLE_SVG.format(i=1)}<div class="btxt"><div id="bt0" class="bdots">&bull;&bull;&bull;</div><div id="bt1">AKU DIUJI,</div><div id="bt2">AKU TAK CUKUP DUIT</div></div></div>
    {minis}
  </div>
  <div id="sc4">
    {pawn("pa", "", 230, 372, *MINT)}
    {pawn("pb", "", 640, 372, *PLUM)}
    {coin("ba", "A", *MINT, 74, 248, 268)}
    {coin("bb", "B", *PLUM, 74, 658, 268)}
    <div id="la" class="pill tag" style="left:178px;top:584px">SAHABAT</div>
    <div id="lb" class="pill tag" style="left:607px;top:584px">MUSUH</div>
    <div id="tear" class="tear"></div>
    <div id="sp1" class="spark" style="left:610px;top:300px"></div><div id="sp2" class="spark" style="left:790px;top:330px"></div><div id="sp3" class="spark" style="left:700px;top:255px"></div>
  </div>
  {coin("coin3", "3", *BUTTER, 220, 380, 150)}
  <div id="biglab3" class="biglab">ORANG YANG KITA<br>BOLEH PERCAYAI</div>
  <div id="hdr3" class="pill hdr">ORANG YANG KITA BOLEH PERCAYAI</div>
  <div id="sc5">
    {pawn("kita", "", 150, 410, *SKY)}
    {pawn("trust", "", 700, 410, *PEACH, extra='<div class="chestheart"></div>')}
    <div id="bub2" class="bubble sm">{BUBBLE_SVG.format(i=2)}<div class="btxt"><div class="bdots">&bull;&bull;&bull;</div></div></div>
    <div id="heart" class="heart">{HEART_SVG}</div>
    <div id="hglow" class="glow" style="left:95px;top:160px"></div>
    <div id="advice" class="advice"><div></div><div></div><div></div></div>
  </div>
  <div id="sc6">
    {coin("r1", "1", *MINT, 150, 95, 175)}{coin("r2", "2", *CORAL, 150, 415, 175)}{coin("r3", "3", *BUTTER, 150, 735, 175)}
    <div id="rl1" class="rlab" style="left:20px">KEMBALI<br>PADA ALLAH</div>
    <div id="rl2" class="rlab" style="left:340px">JANGAN SEBAR<br>UMUMKAN</div>
    <div id="rl3" class="rlab" style="left:660px">ORANG YANG<br>KITA BOLEH<br>PERCAYAI</div>
  </div>
</div>'''

TAG = f'''<div id="tag" class="clip" data-start="{S(1.78):.2f}" data-duration="{R(6.30)-S(1.78):.2f}" data-track-index="3">
  <div class="tagpill"><div id="pin" class="pin">{PIN_SVG}</div><span>MASJID QUBA'</span></div></div>'''

# ---------------- animation timeline ----------------
def a(s): A.append(s)
# V1 location tag
t = S(1.78)
a(f'tl.fromTo("#tag .tagpill", {{scale: 0.4, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2)"}}, {t:.2f});')
a(f'tl.fromTo("#pin", {{y: -120, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.55, ease: "bounce.out"}}, {t+0.15:.2f});')
a(f'tl.to("#tag .tagpill", {{y: -8, duration: 1.2, ease: "sine.inOut", yoyo: true, repeat: 2}}, {t+0.6:.2f});')
a(f'tl.to("#tag .tagpill", {{scale: 0.6, opacity: 0, duration: 0.3, ease: "power2.in"}}, {R(6.0):.2f});')

def stage_in(sel, t):
    a(f'tl.fromTo("{sel}", {{y: -60, scale: 0.9, opacity: 0}}, {{y: 0, scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.6)"}}, {t:.2f});')
def stage_out(sel, t):
    a(f'tl.to("{sel}", {{y: -40, scale: 0.92, opacity: 0, duration: 0.32, ease: "power2.in"}}, {t:.2f});')
def badge_intro(n, t_in, t_lab, t_shrink):
    a(f'tl.fromTo("#coin{n}", {{scale: 0, rotation: -40}}, {{scale: 1, rotation: 0, duration: 0.6, ease: "back.out(2.2)"}}, {t_in:.2f});')
    a(f'tl.fromTo("#biglab{n}", {{y: 30, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.35, ease: "back.out(2)"}}, {t_lab:.2f});')
    # shrink coin into the header corner (coin is 220 at 380,150 -> 96 at 34,28)
    a(f'tl.to("#coin{n}", {{x: -408, y: -184, scale: 0.44, duration: 0.5, ease: "power3.inOut"}}, {t_shrink:.2f});')
    a(f'tl.to("#biglab{n}", {{opacity: 0, y: -20, duration: 0.25}}, {t_shrink:.2f});')
    a(f'tl.fromTo("#hdr{n}", {{x: -30, opacity: 0}}, {{x: 0, opacity: 1, duration: 0.35, ease: "power2.out"}}, {t_shrink+0.25:.2f});')
def pop(sel, t, d=0.45, to=1):
    a(f'tl.fromTo("{sel}", {{scale: 0, opacity: 0}}, {{scale: {to}, opacity: 1, duration: {d}, ease: "back.out(2.2)"}}, {t:.2f});')
def hop(sel, t, x, height=60):
    a(f'tl.to("{sel}", {{x: {x}, duration: 0.42, ease: "power1.inOut"}}, {t:.2f});')
    a(f'tl.to("{sel}", {{y: -{height}, duration: 0.21, ease: "power2.out", yoyo: true, repeat: 1}}, {t:.2f});')

# --- Stage A: tip 1, exam analogy (V2). Stage exits at "dengan Allah" (V2b: no animation) ---
stage_in("#stageA", R(12.0))
badge_intro(1, R(12.05), S(12.62), S(15.38) - 0.2)
pop("#desk", S(15.38)); pop("#folder", S(15.38) + 0.2)                     # "skema jawapan"
pop("#teacher", S(16.86))                                                  # "pembuat soalan"
a(f'tl.fromTo("#paper", {{x: -260, rotation: -20, opacity: 0}}, {{x: 0, rotation: -6, opacity: 1, duration: 0.5, ease: "back.out(1.4)"}}, {S(17.60):.2f});')  # "di sekolah"
pop("#student", S(18.18))                                                  # "kita diuji"
a(f'tl.to("#ph1", {{rotationX: 90, opacity: 0, duration: 0.2}}, {S(20.18)-0.1:.2f});')   # "universiti"
a(f'tl.fromTo("#ph2", {{rotationX: -90, opacity: 0}}, {{rotationX: 0, opacity: 1, duration: 0.25}}, {S(20.18)+0.1:.2f});')
a(f'tl.to("#paper", {{rotation: -2, duration: 0.09, yoyo: true, repeat: 5, ease: "sine.inOut"}}, {S(22.86):.2f});')       # "ujian kita, exam kita"
a(f'tl.to("#folder", {{y: -16, duration: 0.22, yoyo: true, repeat: 3, ease: "sine.inOut"}}, {S(24.32):.2f});')         # "skema jawapan daripada cikgu"
a(f'tl.fromTo("#glowA", {{scale: 0.6, opacity: 0}}, {{scale: 1.3, opacity: 0.9, duration: 0.5, ease: "power2.out", yoyo: true, repeat: 1}}, {S(24.32):.2f});')
for k, tt in enumerate((26.30, 27.08, 29.74, 30.64)):                     # "semakin ... nak dapat ... jawapan tu ... dekat"
    hop("#student", S(tt), 52 * (k + 1))
a(f'tl.to("#flid", {{rotation: -12, y: 10, x: -8, duration: 0.4, ease: "back.out(2)"}}, {S(31.00):.2f});')                               # "dekat": folder opens
a(f'tl.fromTo("#check", {{y: 30, opacity: 0}}, {{y: -95, opacity: 1, duration: 0.45, ease: "back.out(2)"}}, {S(31.00)+0.1:.2f});')
stage_out("#stageA", S(31.62) + 0.05)

# --- Stage B: tip 2 (V3, V4) ---
stage_in("#stageB", R(40.96))
badge_intro(2, R(41.0), S(41.50), S(42.52) - 0.25)
pop("#aku", S(42.52) - 0.1)
a(f'tl.fromTo("#bub", {{scale: 0, opacity: 0, transformOrigin: "20% 100%"}}, {{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)"}}, {S(42.52):.2f});')
pop("#bt0", S(42.52) + 0.1, 0.3)
a(f'tl.to("#bt0", {{opacity: 0, duration: 0.15}}, {S(43.42)-0.1:.2f});')
pop("#bt1", S(43.42), 0.3); pop("#bt2", S(44.20), 0.3)                    # "aku diuji, aku tak cukup duit"
a(f'tl.to("#bub", {{rotation: 3, duration: 0.18, yoyo: true, repeat: 5, ease: "sine.inOut"}}, {S(45.60):.2f});')
for i in range(len(crowd_pos)):                                           # "dan kita sebar umumkan" -> crowd appears
    pop(f"#cr{i}", S(47.72) + 0.06 * i, 0.35, to=0.62)
# burst: bubble splits into minis that fly to every person ("sebar umumkan, kita beritahu orang lain")
tb = S(48.04)
a(f'tl.to("#bub", {{scale: 1.15, duration: 0.15, ease: "power1.out"}}, {tb:.2f});')
a(f'tl.to("#bub", {{scale: 0, opacity: 0, duration: 0.2, ease: "power2.in"}}, {tb+0.15:.2f});')
for i, (x, y) in enumerate(crowd_pos):
    tx, ty = x + 34 - 230, y + 10 - 240          # from bubble centre (230,240) to each head
    a(f'tl.fromTo("#mb{i}", {{x: 0, y: 0, scale: 0.3, opacity: 0}}, {{x: {tx}, y: {ty}, scale: 1, opacity: 1, duration: 0.7, ease: "power2.out"}}, {tb+0.2+0.07*i:.2f});')
    a(f'tl.to("#mb{i}", {{scale: 0, opacity: 0, duration: 0.2}}, {tb+0.95+0.07*i:.2f});')
    a(f'tl.to("#cr{i}", {{y: -14, duration: 0.15, yoyo: true, repeat: 1}}, {tb+0.85+0.07*i:.2f});')
# V4: two possibilities
t2 = S(49.90)
a(f'tl.to("#sc2", {{opacity: 0, scale: 0.85, duration: 0.35, ease: "power2.in"}}, {t2:.2f});')
pop("#pa", S(50.72)); pop("#pb", S(50.72) + 0.12)                          # "dua"
pop("#ba", S(50.98), 0.35); pop("#bb", S(50.98) + 0.12, 0.35)              # "kemungkinan"
pop("#la", S(52.34), 0.3)                                                   # "sahabat kita sedih"
ts = S(52.90)
a(f'tl.to("#pa .smile", {{opacity: 0, duration: 0.15}}, {ts:.2f});')
a(f'tl.to("#pa .sad", {{opacity: 1, duration: 0.15}}, {ts:.2f});')
a(f'tl.to("#pa .head", {{rotation: 14, y: 8, duration: 0.5, ease: "power2.out"}}, {ts:.2f});')
a(f'tl.to("#pa .body", {{scaleY: 0.9, duration: 0.5, ease: "power2.out"}}, {ts:.2f});')
a(f'tl.fromTo("#tear", {{y: 0, opacity: 0}}, {{y: 70, opacity: 1, duration: 0.9, ease: "power1.in"}}, {ts+0.3:.2f});')
a(f'tl.to("#tear", {{opacity: 0, duration: 0.2}}, {ts+1.2:.2f});')
tb2 = S(53.92)                                                              # "nak bantu": reach out, then droop
a(f'tl.to("#pa .ar", {{rotation: -70, duration: 0.3, ease: "back.out(2)"}}, {tb2-0.3:.2f});')
a(f'tl.to("#pa .ar", {{rotation: 10, duration: 0.5, ease: "power2.in"}}, {S(54.04)+0.25:.2f});')
pop("#lb", S(55.24), 0.3)                                                   # "musuh kita gembira"
tg = S(55.76)
a(f'tl.to("#pb .smile", {{opacity: 0, duration: 0.1}}, {tg:.2f});')
a(f'tl.to("#pb .grin", {{opacity: 1, duration: 0.1}}, {tg:.2f});')
a(f'tl.to("#pb", {{y: -46, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 5}}, {tg:.2f});')
for k in (1, 2, 3):
    a(f'tl.fromTo("#sp{k}", {{scale: 0, opacity: 0, rotation: 0}}, {{scale: 1, opacity: 1, rotation: 90, duration: 0.35, ease: "back.out(3)", yoyo: true, repeat: 1}}, {tg+0.12*k:.2f});')
# --- tip 3 (V5) ---
t3 = S(56.36)
a(f'tl.to(["#sc4", "#hdr2"], {{opacity: 0, duration: 0.3}}, {t3:.2f});')
a(f'tl.to("#coin2", {{scale: 0, duration: 0.3, ease: "back.in(2)"}}, {t3:.2f});')
badge_intro(3, t3 + 0.1, S(57.14), S(58.14) - 0.25)
pop("#kita", S(58.14))
a(f'tl.fromTo("#bub2", {{scale: 0, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)"}}, {S(58.64):.2f});')
pop("#trust", S(59.46))                                                    # "orang yang kita boleh percayai"
tp = S(60.80)                                                              # bubble travels to ONE trusted person only
a(f'tl.to("#bub2", {{x: 520, duration: 0.9, ease: "power1.inOut"}}, {tp:.2f});')
a(f'tl.to("#bub2", {{y: -70, duration: 0.45, ease: "power1.out", yoyo: true, repeat: 1}}, {tp:.2f});')
a(f'tl.to("#bub2", {{scale: 0.2, opacity: 0, duration: 0.25}}, {tp+0.8:.2f});')
a(f'tl.to("#trust .head", {{rotation: 8, duration: 0.18, yoyo: true, repeat: 3}}, {tp+0.95:.2f});')
th = S(61.42)                                                              # restless heart
a(f'tl.fromTo("#heart", {{scale: 0, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)"}}, {th:.2f});')
tc = S(64.54)
n = int((tc - (th + 0.45)) / 0.13)
a(f'tl.fromTo("#heart svg", {{rotation: -7, scaleX: 1.06, scaleY: 0.94}}, {{rotation: 7, scaleX: 0.94, scaleY: 1.06, duration: 0.13, ease: "sine.inOut", yoyo: true, repeat: {n}}}, {th+0.45:.2f});')
ta = S(63.90)                                                              # "dengan nasihat dia": advice travels to the heart
a(f'tl.fromTo("#advice", {{x: 0, y: 0, scale: 0, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2)"}}, {ta:.2f});')
a(f'tl.to("#advice", {{x: -440, duration: 0.7, ease: "power1.inOut"}}, {ta+0.2:.2f});')
a(f'tl.to("#advice", {{y: -60, duration: 0.35, ease: "power1.out", yoyo: true, repeat: 1}}, {ta+0.2:.2f});')
a(f'tl.to("#advice", {{scale: 0, opacity: 0, duration: 0.2}}, {ta+0.85:.2f});')
a(f'tl.to("#heart svg", {{rotation: 0, scaleX: 1, scaleY: 1, duration: 0.9, ease: "elastic.out(1, 0.4)"}}, {max(tc, ta+0.9):.2f});')
a(f'tl.fromTo("#hglow", {{scale: 0.7, opacity: 0}}, {{scale: 1.35, opacity: 0.85, duration: 0.8, ease: "sine.out", yoyo: true, repeat: 3}}, {max(tc, ta+0.9):.2f});')
a(f'tl.to("#heart", {{scale: 1.06, duration: 1.0, ease: "sine.inOut", yoyo: true, repeat: 1}}, {max(tc, ta+0.9)+0.9:.2f});')
# --- recap (V6) ---
t6 = S(67.26)
a(f'tl.to(["#sc5", "#hdr3"], {{opacity: 0, duration: 0.3}}, {t6:.2f});')
a(f'tl.to("#coin3", {{scale: 0, duration: 0.3, ease: "back.in(2)"}}, {t6:.2f});')
for k, tt in ((1, 68.46), (2, 68.82), (3, 69.38)):
    a(f'tl.fromTo("#r{k}", {{scale: 0, opacity: 0, rotation: -30}}, {{scale: 1, opacity: 1, rotation: 0, duration: 0.5, ease: "back.out(2.4)"}}, {S(tt):.2f});')
    a(f'tl.fromTo("#rl{k}", {{y: 20, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.3, ease: "power2.out"}}, {S(tt)+0.15:.2f});')
stage_out("#stageB", S(72.12))

INIT = '''
gsap.set(["#coin1","#coin2","#coin3","#biglab1","#biglab2","#biglab3","#hdr1","#hdr2","#hdr3"], {opacity: 1});
gsap.set(["#hdr1","#hdr2","#hdr3","#biglab1","#biglab2","#biglab3"], {opacity: 0});
gsap.set(["#coin1","#coin2","#coin3"], {scale: 0});
gsap.set(["#desk","#folder","#teacher","#student","#aku","#bub","#pa","#pb","#ba","#bb","#la","#lb","#kita","#trust","#bub2","#heart","#r1","#r2","#r3"], {scale: 0, opacity: 0});
gsap.set(["#bt0","#bt1","#bt2"], {scale: 0, opacity: 0});
gsap.set(["#cr0","#cr1","#cr2","#cr3","#cr4","#cr5","#cr6"], {scale: 0, opacity: 0});
gsap.set(["#paper","#ph2","#check","#tear","#glowA","#hglow","#advice","#sp1","#sp2","#sp3","#rl1","#rl2","#rl3"], {opacity: 0});
gsap.set(["#mb0","#mb1","#mb2","#mb3","#mb4","#mb5","#mb6"], {opacity: 0});
gsap.set([".sad", ".grin"], {opacity: 0});
gsap.set("#flid", {transformOrigin: "0% 100%"});
gsap.set([".arm.ar"], {transformOrigin: "50% 8%"});
'''

# ---------------- page ----------------
vids = []
for k, (es, ss, d, sc) in enumerate(SEGS):
    vids.append(f'<video id="v{k}" class="clip seg" src="footage_voiceclean.mp4" playsinline data-start="{es:.2f}" data-duration="{d:.2f}" data-media-start="{ss:.2f}" data-track-index="0" data-has-audio="true" data-layout-allow-overflow style="transform: scale({sc}); transform-origin: 50% 56%;"></video>')

CSS = open(__file__.replace("build_comp.py", "style.css")).read()
page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&display=block" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
{chr(10).join(caps_html)}
{TAG}
{STAGE_A}
{STAGE_B}
<audio id="music" src="assets/music_arab.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="4" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
{INIT}
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(A)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
'''
open(OUT, "w").write(page)
json.dump({"total": round(TOTAL, 2), "segments": [{"edit_start": round(es, 2), "src_start": round(ss, 2), "dur": round(d, 2), "scale": sc} for es, ss, d, sc in SEGS],
           "captions": [{"edit_start": cap_starts[k], "src_start": c[0]} for k, c in enumerate(CAPS)]},
          open(OUT.replace("index.html", "timeline.json"), "w"), indent=1)
print("total", round(TOTAL, 2), "segments", len(SEGS), "captions", len(CAPS))
