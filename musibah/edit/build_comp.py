# Generates index.html for "3 Peringkat Musibah". Times below are SOURCE seconds; edl.e() maps them to edit time.
# Word times come from transcript_asal.json and are snapped to the real voice onset in voice_clean.wav.
import sys, html, math, wave
import numpy as np
from edl import SEGS, TOTAL, e

OUT = sys.argv[1]
VOICE = sys.argv[2] if len(sys.argv) > 2 else "voice_clean.wav"

w = wave.open(VOICE); SR = w.getframerate()
A = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
H = int(SR * 0.01)
DB = 20 * np.log10(np.sqrt(np.add.reduceat(A[: len(A) // H * H] ** 2, np.arange(0, len(A) // H * H, H)) / H) + 1e-9)

def on(src):
    """edit time of the first voiced 10 ms frame at/after a word's (early) Whisper start."""
    i0 = max(0, int((src - 0.06) * 100)); i1 = min(len(DB), int((src + 1.2) * 100))
    for i in range(i0, i1):
        if DB[i] > -30: return e(i / 100)
    return e(src)

# ---------- captions: (src_start, [line | (src_time, line)]) ; [word] = yellow ----------
CAPS = [
 (0.00, ["ASSALAMUALAIKUM", (1.04, "WARAHMATULLAHI"), (1.54, "WABARAKATUH")]),
 (1.86, ["SEKARANG SAYA", (2.66, "BERADA DI"), (3.26, "[JABAL MALAIKAT]")]),
 (4.14, ["DI TEMPAT", (5.16, "PEPERANGAN [BADAR]")]),
 (5.84, ["SAYA NAK KONGSI", (7.40, "HARI NI")]),
 (8.66, ["TENTANG", (9.46, "[MUSIBAH-MUSIBAH]")]),
 (10.36, ["YANG ALLAH BAGI", (11.16, "KEPADA KITA")]),
 (11.72, ["SEBAGAI", (12.02, "HAMBA-NYA")]),
 (12.52, ["ADA [TIGA] JENIS", (13.88, "KATEGORI")]),
 (14.32, ["YANG PERTAMA", (15.54, "MUSIBAH ITU"), (16.74, "SEBAGAI [UJIAN]")]),
 (17.62, ["YANG KEDUA", (19.68, "MUSIBAH ITU"), (20.86, "SEBAGAI [TEGURAN]")]),
 (21.68, ["YANG KETIGA", (23.40, "MUSIBAH ITU"), (24.58, "SEBAGAI [AZAB]")]),
 (25.60, ["ATAUPUN MEMANG", (26.36, "[BALASAN]")]),
 (26.86, ["JADI APABILA", (28.66, "KITA TERIMA")]),
 (29.70, ["SEGALA MUSIBAH"]),
 (31.02, ["RASA SUSAH", (31.92, "RASA KESULITAN")]),
 (33.00, ["KITA KENA", (34.40, "[CHECK] DIRI KITA")]),
 (35.14, ["ADAKAH MUSIBAH", (37.18, "YANG KITA TERIMA NI")]),
 (38.02, ["SEBAGAI [UJIAN]"]),
 (38.80, ["YANG NAK", (39.72, "MENINGKATKAN"), (40.58, "[IMAN] KITA")]),
 (41.54, ["[NAIK DARJAT]"]),
 (42.46, ["ATAUPUN SEBAGAI", (43.88, "[TEGURAN]")]),
 (44.44, ["YANG SELAMA INI", (45.16, "MUNGKIN KITA"), (45.82, "[BERAMAL SOLEH]")]),
 (47.20, ["TETAPI SELEPAS", (48.12, "DIBERI [NIKMAT]")]),
 (48.82, ["KITA [LUPA]", (50.40, "DENGAN ALLAH")]),
 (50.96, ["ALLAH [TEGUR] KITA"]),
 (52.12, ["AGAR KITA", (52.70, "[KEMBALI SEMULA]")]),
 (53.52, ["PADA JALAN", (53.98, "YANG [BENAR]")]),
 (55.02, ["ATAU INI ADALAH", (56.16, "[BALASAN]")]),
 (56.72, ["BALASAN", (56.80, "DARIPADA ALLAH")]),
 (57.42, ["YANG KITA SUDAH", (58.52, "[ALPA] DENGAN ALLAH")]),
 (59.62, ["MAKANYA MUSIBAH", (61.72, "ITU ADA"), (62.14, "[TIGA] KATEGORI")]),
 (63.66, ["DAN KITA", (64.92, "SAMA-SAMA"), (65.54, "[MUHASABAH] DIRI")]),
 (66.36, ["KITA DI [PERINGKAT]", (68.48, "YANG MANA")]),
 (68.84, ["ADAKAH [UJIAN]", (69.86, "ADAKAH [TEGURAN]")]),
 (70.74, ["ATAU INI [BALASAN]"]),
 (71.96, ["YANG ALLAH", (72.34, "NAK BAGI"), (72.70, "KEPADA KITA")]),
 (76.40, ["TUAN-TUAN", (76.80, "PUAN-PUAN"), (77.14, "SAHABAT SEMUA")]),
 (78.98, ["MUSIBAH YANG", (79.80, "TERJADI KEPADA")]),
 (80.32, ["[TENTERA BADAR] INI"]),
 (81.68, ["YANG BERSAMA", (82.32, "NABI SAW")]),
 (82.94, ["[313] INI"]),
 (84.06, ["INI ADALAH", (85.12, "[UJIAN]")]),
 (85.82, ["UNTUK", (86.72, "MENINGKATKAN"), (87.28, "[IMAN] MEREKA")]),
 (88.31, ["NAIKKAN [MARTABAT]"]),
 (89.32, ["TENTERA BADAR", (90.32, "[313] ORANG")]),
 (91.50, ["KITA DI PIHAK", (92.98, "YANG MANA?")]),
 (93.83, ["KITA DI [LEVEL]", (95.34, "YANG MANA?")]),
 (96.66, ["ASSALAMUALAIKUM"]),
]

# ---------- zoom per footage segment (alternate 1.00 / 1.10 to hide the pause cuts) ----------
ZOOM = [1.00 if k % 2 == 0 else 1.10 for k in range(len(SEGS))]
ZOOM[9] = 1.12
PUSH = [(8, 1.00, 1.05, e(63.66)), (9, 1.12, 1.16, None)]  # (H) slow push-in over "muhasabah ... peringkat yang mana"

# ---------- graphic beats (edit times) ----------
T = dict(
 tag_in=e(1.86), tag_out=on(5.84),
 c_in=on(12.52), c_slots=on(13.24), c_u=on(17.02), c_t=on(21.20), c_b=on(25.02), c_out=e(27.20),
 d_in=e(33.88), d_check=on(34.40),
 u_hi=on(38.20), u_stairs=on(38.80), u1=on(39.72), u2=on(40.58), u3=on(41.54), u4=on(42.06),
 t_hi=on(43.88), t_walk=on(45.82), t_walk_end=on(48.44), t_lupa=on(49.74), t_lupa_end=on(50.96), t_tegur=on(51.46),
 t_back=on(52.70), t_back_end=on(53.52), t_jalan=on(53.74), t_jalan_end=e(54.42),
 b_hi=on(56.16), s2_out=e(59.70),
 i_in=on(68.84), i_u=on(69.28), i_t=on(70.28), i_b=on(71.60), i_out=e(73.36),
 k_in=on(80.32), k_313=on(82.94), k_u=on(85.12), k1=on(86.72), k2=on(87.28), k3=on(88.31), k4=on(88.76), k_313b=on(90.32), k_out=on(91.50),
 l_in=on(91.50), l_q=on(93.08), l_q2=on(95.60), l_out=e(96.12),
)

# ---------- teguran path: the road, a detour (lupa) and the way back (kembali semula) ----------
ROAD_Y, X0 = 120, 70
P = [("L", (70, 120), (370, 120)),
     ("C", (370, 120), (460, 120), (470, 250), (560, 250)),
     ("C", (560, 250), (650, 250), (660, 120), (750, 120)),
     ("L", (750, 120), (880, 120))]
def seglen(s):
    if s[0] == "L": return math.dist(s[1], s[2])
    p = np.array(s[1:]); tt = np.linspace(0, 1, 400)[:, None]
    pts = (1-tt)**3*p[0] + 3*(1-tt)**2*tt*p[1] + 3*(1-tt)*tt**2*p[2] + tt**3*p[3]
    return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum())
L = [seglen(s) for s in P]; CUM = np.cumsum([0] + L)
PATH_D = "M70 120 L370 120 C460 120 470 250 560 250 C650 250 660 120 750 120 L880 120"
PLEN = float(CUM[-1])

def chip(cls, label, num=None, extra=""):
    n = f'<span class="num">{num}</span>' if num else ""
    return f'<div class="chip {cls}" {extra}>{n}<span class="lab">{label}</span></div>'

def chips_row(prefix, width=280, gap=30, left=30):
    out = []
    for j, (c, lab) in enumerate((("u", "UJIAN"), ("t", "TEGURAN"), ("b", "BALASAN"))):
        out.append(chip(f"c-{c}", lab, extra=f'id="{prefix}{c}" style="left:{left + j*(width+gap)}px; width:{width}px"'))
    return "".join(out)

STAIRS = '''<svg class="stairs" viewBox="0 0 960 290" width="960" height="290">
  <path d="M120 262 H300 V202 H480 V142 H660 V82 H840 V262 Z" fill="rgba(255,210,31,0.10)"/>
  <path d="M120 262 H300 V202 H480 V142 H660 V82 H840" fill="none" stroke="rgba(255,255,255,0.75)" stroke-width="6" stroke-linejoin="round"/>
  <path class="top" d="M660 82 H840" fill="none" stroke="#FFD21F" stroke-width="10" stroke-linecap="round" opacity="0"/>
</svg>'''
STEP_XY = [(210, 262), (390, 202), (570, 142), (750, 82)]  # dot rests on each step (centre x, top y)

def stairs_dot_anim(dot, times, prefix):
    a = []
    x0, y0 = STEP_XY[0]
    a.append(f'tl.set("{dot}", {{x: {x0-20}, y: {y0-40}}}, 0);')
    for k, t in enumerate(times[1:], start=1):
        x, y = STEP_XY[k]; px, py = STEP_XY[k-1]
        a.append(f'tl.to("{dot}", {{y: {py-40-70}, duration: 0.18, ease: "power2.out"}}, {t:.2f});')
        a.append(f'tl.to("{dot}", {{x: {x-20}, duration: 0.32, ease: "power1.inOut"}}, {t:.2f});')
        a.append(f'tl.to("{dot}", {{y: {y-40}, duration: 0.16, ease: "power2.in"}}, {t+0.18:.2f});')
    a.append(f'tl.to("{prefix} .stairs .top", {{opacity: 1, duration: 0.3}}, {times[-1]+0.3:.2f});')
    a.append(f'tl.fromTo("{dot}", {{boxShadow: "0 0 0px rgba(255,210,31,0)"}}, {{boxShadow: "0 0 36px rgba(255,210,31,1)", duration: 0.35}}, {times[-1]+0.3:.2f});')
    return a

def render_text(t):
    out = []; i = 0
    while i < len(t):
        if t[i] == "[":
            j = t.index("]", i); out.append(f'<span class="hl">{html.escape(t[i+1:j])}</span>'); i = j + 1
        else:
            j = i
            while j < len(t) and t[j] != "[": j += 1
            out.append(html.escape(t[i:j])); i = j
    return "".join(out)

def clip(id_, start, end, inner, track, cls="clip", style=""):
    return f'<div id="{id_}" class="{cls}" data-start="{start:.2f}" data-duration="{end-start:.2f}" data-track-index="{track}" style="{style}">{inner}</div>'

# ---------- footage ----------
vids, anim = [], []
for k, (es, ss, d) in enumerate(SEGS):
    vids.append(f'<video id="v{k}" class="clip seg" src="footage_voiceclean.mp4" playsinline data-has-audio="true" data-start="{es:.2f}" data-duration="{d:.2f}" data-media-start="{ss:.2f}" data-track-index="0" data-layout-allow-overflow></video>')
    anim.append(f'tl.set("#v{k}", {{scale: {ZOOM[k]}}}, 0);')
for k, z0, z1, t0 in PUSH:
    es, ss, d = SEGS[k]; t0 = es if t0 is None else t0
    anim.append(f'tl.fromTo("#v{k}", {{scale: {z0}}}, {{scale: {z1}, duration: {es+d-t0:.2f}, ease: "none"}}, {t0:.2f});')

# ---------- captions ----------
caps = []
CT = [on(s) if s > 0 else 0.0 for s, _ in CAPS]
for k, (s, lines) in enumerate(CAPS):
    st = CT[k]; en = CT[k+1] if k+1 < len(CAPS) else TOTAL
    if en - st < 0.05: continue
    inner = ""
    for j, ln in enumerate(lines):
        t, txt = (st, ln) if isinstance(ln, str) else (max(st, on(ln[0])), ln[1])
        inner += f'<div class="ln l{j}">{render_text(txt)}</div>'
        anim.append(f'tl.fromTo("#cap{k} .l{j}", {{scale: 0.8, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.16, ease: "back.out(2.2)"}}, {t:.2f});')
    caps.append(clip(f"cap{k}", st, en, f'<div class="cap-in">{inner}</div>', 1, "clip cap", "") .replace('class="clip cap"', 'class="clip cap" data-layout-allow-safe-zone data-layout-allow-on-face'))

def fade_in_out(sel, t_in, t_out, y=-20):
    return [f'tl.fromTo("{sel}", {{opacity: 0, y: {y}}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power2.out"}}, {t_in:.2f});',
            f'tl.to("{sel}", {{opacity: 0, duration: 0.25}}, {t_out-0.27:.2f});']

g = []  # graphic clips
# (B) location tag
g.append(clip("tag", T["tag_in"], T["tag_out"], '<div class="pill"><svg viewBox="0 0 24 24"><path fill="#FFD21F" d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>Jabal Malaikat, Badar</div>', 2))
anim += fade_in_out("#tag .pill", T["tag_in"], T["tag_out"])

# (C) one musibah branching into three
CLOUD = '<svg class="cloud" viewBox="0 0 120 90"><path d="M30 58 a20 20 0 0 1 4-39 a26 26 0 0 1 49 4 a17 17 0 0 1 7 35 Z" fill="#c9ced8"/><g stroke="#8fb6ff" stroke-width="5" stroke-linecap="round"><line x1="40" y1="68" x2="35" y2="82"/><line x1="60" y1="68" x2="55" y2="82"/><line x1="80" y1="68" x2="75" y2="82"/></g></svg>'
branch = '<svg class="branch" viewBox="0 0 960 110" width="960" height="110">' + "".join(
    f'<path id="br{j}" d="M480 0 C480 55 {x} 45 {x} 108" fill="none" stroke="rgba(255,255,255,0.85)" stroke-width="5" stroke-linecap="round"/>'
    for j, x in enumerate((170, 480, 790))) + '</svg>'
cards = ""
for j, (c, lab) in enumerate((("u", "UJIAN"), ("t", "TEGURAN"), ("b", "BALASAN"))):
    cards += f'<div class="card" style="left:{30+j*310}px"><div class="slot"></div><div class="fill f-{c}" id="cf{c}"><span class="num">{j+1}</span><span class="lab">{lab}</span></div></div>'
g.append(clip("sC", T["c_in"], T["c_out"], f'<div class="panel" style="height:420px"><div class="head">{CLOUD}<span>MUSIBAH</span></div>{branch}{cards}</div>', 2))
anim += fade_in_out("#sC .panel", T["c_in"], T["c_out"])
anim.append(f'tl.fromTo("#sC .head", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)"}}, {T["c_in"]:.2f});')
anim.append(f'tl.fromTo("#sC .slot", {{opacity: 0}}, {{opacity: 1, duration: 0.3, stagger: 0.12}}, {T["c_slots"]:.2f});')
for j, c in enumerate("utb"):
    t = T[f"c_{c}"]
    anim.append(f'tl.fromTo("#br{j}", {{strokeDashoffset: 420}}, {{strokeDashoffset: 0, duration: 0.4, ease: "power2.out"}}, {t-0.1:.2f});')
    anim.append(f'tl.fromTo("#cf{c}", {{opacity: 0, scale: 0.7}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)"}}, {t+0.15:.2f});')

# (D-G) check, ujian / teguran / balasan
road = f'''<svg class="road" viewBox="0 0 960 290" width="960" height="290">
  <line class="jalan" x1="50" y1="{ROAD_Y}" x2="910" y2="{ROAD_Y}" stroke="#3FD0C9" stroke-width="10" stroke-linecap="round" opacity="0.4"/>
  <path class="trail" d="{PATH_D}" fill="none" stroke="rgba(255,255,255,0.8)" stroke-width="5" stroke-dasharray="{PLEN:.1f}" stroke-dashoffset="{PLEN:.1f}" stroke-linecap="round"/>
</svg><div class="tdot" style="offset-path: path('{PATH_D}'); offset-rotate: 0deg;"></div><div class="ring"></div>'''
s2 = (f'<div class="panel" style="height:132px">{chips_row("k2")}<div class="mag">?</div>'
      f'<div class="stage st-u">{STAIRS}<div class="dot" id="d2"></div></div><div class="stage st-t">{road}</div></div>')
g.append(clip("s2", T["d_in"], T["s2_out"], s2, 2))
anim += fade_in_out("#s2 .panel", T["d_in"], T["s2_out"])
anim.append(f'tl.fromTo("#s2 .chip", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.3, stagger: 0.08}}, {T["d_in"]:.2f});')
# check: "?" sweeps across the three
anim.append(f'tl.fromTo("#s2 .mag", {{x: 90, opacity: 0}}, {{x: 90, opacity: 1, duration: 0.15}}, {T["d_check"]:.2f});')
anim.append(f'tl.to("#s2 .mag", {{x: 710, duration: 1.3, ease: "power1.inOut"}}, {T["d_check"]+0.16:.2f});')
anim.append(f'tl.to("#s2 .mag", {{opacity: 0, duration: 0.2}}, {T["d_check"]+1.45:.2f});')
HI = {"u": "#FFD21F", "t": "#3FD0C9", "b": "#A63A28"}
def hi(sel, c, t, others):
    a = [f'tl.to("{sel}{c}", {{backgroundColor: "{HI[c]}", color: "{"#fff" if c=="b" else "#14161c"}", scale: 1.06, opacity: 1, duration: 0.25}}, {t:.2f});']
    for o in others:
        a.append(f'tl.to("{sel}{o}", {{backgroundColor: "rgba(0,0,0,0)", color: "{HI[o] if o!="b" else "#E07A62"}", scale: 1, opacity: 0.35, duration: 0.25}}, {t:.2f});')
    return a
# ujian: climb the stairs (panel grows only when the stage is needed)
anim += hi("#k2", "u", T["u_hi"], "tb")
anim.append(f'tl.to("#s2 .panel", {{height: 430, duration: 0.35, ease: "power2.out"}}, {T["u_stairs"]-0.35:.2f});')
anim.append(f'tl.fromTo("#s2 .st-u", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {T["u_stairs"]:.2f});')
anim += stairs_dot_anim("#d2", [T["u_stairs"], T["u1"], T["u3"], T["u4"]], "#s2")
anim.append(f'tl.to("#s2 .st-u", {{opacity: 0, duration: 0.25}}, {T["t_hi"]-0.3:.2f});')
# teguran: walk the road, drift off on "lupa", called back on "tegur", back on the road on "kembali semula"
anim += hi("#k2", "t", T["t_hi"], "ub")
anim.append(f'tl.fromTo("#s2 .st-t", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {T["t_hi"]+0.1:.2f});')
def walk(d0, d1, t0, t1, ease):
    return [f'tl.to("#s2 .tdot", {{offsetDistance: "{d1:.1f}px", duration: {t1-t0:.2f}, ease: "{ease}"}}, {t0:.2f});',
            f'tl.to("#s2 .trail", {{strokeDashoffset: {PLEN-d1:.1f}, duration: {t1-t0:.2f}, ease: "{ease}"}}, {t0:.2f});']
anim.append(f'tl.set("#s2 .tdot", {{offsetDistance: "0px"}}, 0);')
anim.append(f'tl.set("#s2 .trail", {{strokeDashoffset: {PLEN:.1f}}}, 0);')
anim += walk(0, CUM[1], T["t_walk"], T["t_walk_end"], "none")
anim += walk(CUM[1], CUM[2], T["t_lupa"], T["t_lupa_end"], "power1.in")
anim.append(f'tl.set("#s2 .ring", {{opacity: 0}}, 0);')
anim.append(f'tl.fromTo("#s2 .ring", {{scale: 0.4, opacity: 1}}, {{scale: 2.4, opacity: 0, duration: 0.7, ease: "power2.out"}}, {T["t_tegur"]:.2f});')
anim += walk(CUM[2], CUM[3], T["t_back"], T["t_back_end"], "power1.inOut")
anim += walk(CUM[3], CUM[4], T["t_jalan"], T["t_jalan_end"], "power1.out")
anim.append(f'tl.to("#s2 .jalan", {{opacity: 1, duration: 0.4}}, {T["t_jalan"]:.2f});')
anim.append(f'tl.to("#s2 .st-t", {{opacity: 0, duration: 0.3}}, {T["b_hi"]-0.35:.2f});')
# balasan: quiet, darker, no motion
anim.append(f'tl.to("#s2 .panel", {{height: 132, duration: 0.35, ease: "power2.inOut"}}, {T["b_hi"]-0.3:.2f});')
anim += hi("#k2", "b", T["b_hi"], "ut")

# (I) recap: one by one
g.append(clip("sI", T["i_in"], T["i_out"], f'<div class="panel" style="height:132px">{chips_row("ki")}</div>', 2))
anim += fade_in_out("#sI .panel", T["i_in"], T["i_out"])
anim.append(f'tl.set("#sI .chip", {{opacity: 0.35}}, 0);')
anim += hi("#ki", "u", T["i_u"], "")
anim += hi("#ki", "t", T["i_t"], "u")
anim += hi("#ki", "b", T["i_b"], "t")

# (K) Tentera Badar 313: ujian, the same climb
k = ('<div class="panel" style="height:196px"><div class="kn"><div class="n313">313</div><div class="klab">TENTERA BADAR</div></div>'
     '<svg class="arrow" viewBox="0 0 120 40" width="120" height="40"><path d="M5 20 H100 M82 6 L104 20 L82 34" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
     + chip("c-u", "UJIAN", extra='id="kKu" style="left:600px; top:52px; width:300px"') +
     f'<div class="stage st-k">{STAIRS}<div class="dot" id="dK"></div></div></div>')
g.append(clip("sK", T["k_in"], T["k_out"], k, 2))
anim += fade_in_out("#sK .panel", T["k_in"], T["k_out"])
anim.append(f'tl.fromTo("#sK .klab", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3}}, {T["k_in"]:.2f});')
anim.append(f'tl.fromTo("#sK .n313", {{opacity: 0, scale: 0.5}}, {{opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)"}}, {T["k_313"]:.2f});')
anim.append(f'tl.fromTo("#sK .arrow", {{opacity: 0, x: -20}}, {{opacity: 1, x: 0, duration: 0.3}}, {T["k_u"]-0.15:.2f});')
anim.append(f'tl.fromTo("#kKu", {{opacity: 0, scale: 0.7}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}}, {T["k_u"]:.2f});')
anim += hi("#kK", "u", T["k_u"] + 0.3, "")
anim.append(f'tl.to("#sK .panel", {{height: 440, duration: 0.35, ease: "power2.out"}}, {T["k_u"]:.2f});')
anim.append(f'tl.fromTo("#sK .st-k", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {T["k_u"]+0.3:.2f});')
anim += stairs_dot_anim("#dK", [T["k_u"]+0.3, T["k1"], T["k2"], T["k4"]], "#sK")
anim.append(f'tl.to("#sK .n313", {{scale: 1.15, duration: 0.2, yoyo: true, repeat: 1}}, {T["k_313b"]:.2f});')

# (L) which one are we?
l = f'<div class="panel" style="height:132px">{chips_row("kl", width=240, gap=22, left=24)}<div class="q">?</div></div>'
g.append(clip("sL", T["l_in"], T["l_out"], l, 2))
anim += fade_in_out("#sL .panel", T["l_in"], T["l_out"])
anim.append(f'tl.fromTo("#sL .q", {{opacity: 0, scale: 0.4}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.6)"}}, {T["l_q"]:.2f});')
anim.append(f'tl.to("#sL .q", {{scale: 1.2, duration: 0.2, yoyo: true, repeat: 1}}, {T["l_q2"]:.2f});')

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 40%; }}
      .cap {{ position: absolute; left: 50px; right: 50px; top: 1340px; height: 300px; display: flex; align-items: center; justify-content: center; z-index: 5; }}
      .cap-in {{ text-align: center; font-weight: 900; font-size: 68px; line-height: 1.1; color: #fff; letter-spacing: 0.5px;
                 -webkit-text-stroke: 10px #000; paint-order: stroke fill; text-shadow: 0 6px 18px rgba(0,0,0,0.55); }}
      .ln {{ display: block; white-space: nowrap; }}
      .hl {{ color: #FFD21F; }}
      #tag {{ position: absolute; top: 200px; left: 0; right: 0; display: flex; justify-content: center; z-index: 6; }}
      #tag .pill {{ display: flex; align-items: center; gap: 14px; padding: 16px 32px 16px 24px; border-radius: 999px;
                   background: rgba(14,16,22,0.72); color: #fff; font-weight: 800; font-size: 44px; }}
      #tag svg {{ width: 42px; height: 42px; }}
      .gfx {{ position: absolute; left: 60px; top: 170px; width: 960px; z-index: 6; }}
      .panel {{ position: relative; width: 960px; border-radius: 36px; background: rgba(14,16,22,0.80);
               box-shadow: 0 18px 50px rgba(0,0,0,0.35); overflow: hidden; color: #fff; }}
      .head {{ position: absolute; top: 22px; left: 0; right: 0; display: flex; align-items: center; justify-content: center; gap: 18px;
              font-weight: 900; font-size: 46px; letter-spacing: 6px; }}
      .head .cloud {{ width: 104px; height: 78px; }}
      .branch {{ position: absolute; top: 112px; left: 0; }}
      .branch path {{ stroke-dasharray: 420; stroke-dashoffset: 420; }}
      .card {{ position: absolute; top: 226px; width: 280px; height: 168px; }}
      .card .slot {{ position: absolute; inset: 0; border-radius: 26px; border: 4px dashed rgba(255,255,255,0.35); }}
      .card .fill {{ position: absolute; inset: 0; border-radius: 26px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px;
                    font-weight: 900; font-size: 44px; letter-spacing: 1px; }}
      .fill .num {{ width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 30px; color: #14161c; }}
      .f-u {{ background: rgba(255,210,31,0.16); border: 4px solid #FFD21F; color: #FFD21F; }} .f-u .num {{ background: #FFD21F; }}
      .f-t {{ background: rgba(63,208,201,0.16); border: 4px solid #3FD0C9; color: #3FD0C9; }} .f-t .num {{ background: #3FD0C9; }}
      .f-b {{ background: rgba(166,58,40,0.30); border: 4px solid #C4553F; color: #E07A62; }} .f-b .num {{ background: #C4553F; color: #fff; }}
      .chip {{ position: absolute; top: 24px; height: 84px; border-radius: 22px; display: flex; align-items: center; justify-content: center; gap: 10px;
              font-weight: 900; font-size: 38px; letter-spacing: 1px; border: 4px solid; background: rgba(0,0,0,0); }}
      .c-u {{ border-color: #FFD21F; color: #FFD21F; }} .c-t {{ border-color: #3FD0C9; color: #3FD0C9; }} .c-b {{ border-color: #C4553F; color: #E07A62; }}
      .mag {{ position: absolute; top: 8px; left: 0; width: 116px; height: 116px; border-radius: 50%; border: 8px solid #fff; background: rgba(255,255,255,0.12);
             display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 64px; color: #fff; opacity: 0; }}
      .stage {{ position: absolute; left: 0; top: 130px; width: 960px; height: 290px; opacity: 0; }}
      .dot {{ position: absolute; left: 0; top: 0; width: 40px; height: 40px; border-radius: 50%; background: #FFD21F; border: 5px solid #fff; }}
      .tdot {{ position: absolute; left: 0; top: 0; width: 40px; height: 40px; border-radius: 50%; background: #fff; border: 5px solid #3FD0C9; }}
      .ring {{ position: absolute; left: 520px; top: 210px; width: 80px; height: 80px; border-radius: 50%; border: 6px solid #3FD0C9; opacity: 0; }}
      .kn {{ position: absolute; left: 40px; top: 18px; width: 420px; text-align: center; }}
      .n313 {{ font-weight: 900; font-size: 116px; line-height: 1; color: #fff; }}
      .klab {{ font-weight: 800; font-size: 34px; letter-spacing: 4px; color: #FFD21F; margin-top: 6px; }}
      .arrow {{ position: absolute; left: 470px; top: 74px; }}
      .st-k {{ top: 150px; }}
      .q {{ position: absolute; right: 24px; top: 14px; width: 104px; height: 104px; border-radius: 50%; background: #fff; color: #14161c;
           display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 72px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
      {(chr(10)+"      ").join(vids)}
      {(chr(10)+"      ").join(caps)}
      {(chr(10)+"      ").join(x.replace('class="clip"', 'class="clip gfx"', 1) if not x.startswith('<div id="tag"') else x for x in g)}
      <audio id="music" src="assets/music_calm.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="4" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10)+"      ").join(anim)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page)
print("captions:", len(caps), "total:", TOTAL)
for k_, v in T.items(): print(f"  {k_}={v:.2f}", end="")
print()
