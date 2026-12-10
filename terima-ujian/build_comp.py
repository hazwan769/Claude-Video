# Generates index.html for the "Terima Ujian" edit (HyperFrames).
# Caption and animation times are written in SOURCE time and mapped to EDIT time by e().
import sys, html
OUT = sys.argv[1]

# kept source ranges (approved cuts: 6.40-6.78 "ok,", 22.22-22.80 pause, 32.06-33.56 "skema"+pause, 67.28-67.92 "ok,", tail 74.30-)
KEEP = [(0.00, 6.40), (6.78, 22.22), (22.80, 32.06), (33.56, 67.28), (67.92, 74.30)]
SCALE = [1.00, 1.10, 1.00, 1.10, 1.00]  # punch-in alternates to cover each jump cut
SEGS = []; acc = 0.0
for (a, b), sc in zip(KEEP, SCALE):
    SEGS.append((acc, a, b - a, sc)); acc += b - a
TOTAL = round(acc, 2)

def e(src):
    """source time -> edit time"""
    for es, ss, d, _ in SEGS:
        if ss - 1e-6 <= src <= ss + d + 1e-6:
            return round(es + (src - ss), 2)
    raise ValueError(f"source time {src} is inside a cut")

# captions: (source start, [line | (source time, line)]); [word] = yellow highlight
CAPS = [
 (0.00, ["ASSALAMUALAIKUM"]),
 (1.14, ["HARI NI SAYA BERADA", (1.78, "DI [QUBA']")]),
 (2.40, ["DAN [ALHAMDULILLAH]", (3.00, "SEMUA RAMAI ORANG")]),
 (3.90, ["SEBAB NI", (4.80, "[UMRAH]"), (5.80, "MUSIM SEJUK")]),
 (6.80, ["HARI NI SAYA", (7.58, "NAK KONGSIKAN"), (7.92, "BAHAWA")]),
 (8.46, ["[PANDUAN] ULAMA", (9.36, "ORANG-ORANG SOLEH")]),
 (10.22, ["APABILA MENERIMA", (11.48, "[UJIAN]"), (11.82, "DARIPADA ALLAH")]),
 (12.24, ["YANG PERTAMA", (12.62, "[KEMBALI]"), (13.18, "PADA ALLAH")]),
 (13.64, ["SEBAB APA?", (14.02, "INGAT")]),
 (14.30, ["KATA KUNCI NI"]),
 (15.38, ["[SKEMA JAWAPAN]"]),
 (16.46, ["DARIPADA", (16.86, "[PEMBUAT SOALAN]")]),
 (17.60, ["DI SEKOLAH", (18.18, "KITA DIUJI")]),
 (18.94, ["DI SEKOLAH", (19.82, "DI UNIVERSITI"), (21.10, "KITA DIUJI")]),
 (21.76, ["JADI"]),
 (22.86, ["UJIAN KITA", (23.84, "EXAM KITA")]),
 (24.32, ["[SKEMA JAWAPAN]", (25.10, "DARIPADA CIKGU"), (25.82, "BETUL?")]),
 (26.00, ["SO SEMAKIN KITA", (26.86, "NAK DAPAT")]),
 (27.66, ["[SKEMA JAWAPAN]"]),
 (29.22, ["[HINT HINT]", (29.74, "JAWAPAN TU")]),
 (30.20, ["MESTI KENA", (31.00, "[DEKAT] DENGAN CIKGU")]),
 (31.62, ["DENGAN ALLAH"]),
 (33.58, ["UJIAN HIDUP KITA"]),
 (34.70, ["[SKEMA JAWAPAN]", (35.36, "YANG ADA"), (35.56, "DENGAN ALLAH")]),
 (36.14, ["MAKA NAK DAPAT", (36.86, "JAWAPAN HIDUP KITA")]),
 (38.16, ["UJIAN KITA NI", (39.06, "JAWAPAN NI"), (39.48, "HANYA PADA ALLAH")]),
 (40.04, ["[DEKATLAH]", (40.36, "DENGAN ALLAH")]),
 (40.96, ["YANG KEDUA"]),
 (41.50, ["[JANGAN] KITA", (42.52, "SEBAR UMUMKAN")]),
 (43.42, ["AKU DIUJI", (44.20, "AKU TAK CUKUP DUIT"), (45.14, "SEMUA NI")]),
 (45.60, ["SEBAB APA?"]),
 (46.62, ["APABILA KITA DIUJI"]),
 (47.72, ["DAN KITA", (48.04, "SEBAR UMUMKAN")]),
 (48.98, ["KITA BERITAHU", (49.46, "ORANG LAIN")]),
 (49.90, ["ADA", (50.72, "[DUA KEMUNGKINAN]")]),
 (51.54, ["YANG PERTAMA", (52.34, "SAHABAT KITA [SEDIH]")]),
 (53.32, ["SEBAB TAK BOLEH", (53.92, "NAK BANTU")]),
 (54.50, ["YANG KEDUA", (55.24, "MUSUH KITA"), (55.76, "[GEMBIRA]")]),
 (56.36, ["DAN YANG KETIGA", (57.54, "IALAH")]),
 (58.14, ["KALAU KITA ADA"]),
 (59.46, ["ORANG YANG KITA", (60.54, "[BOLEH PERCAYAI]")]),
 (61.42, ["ADA ORANG YANG", (62.58, "BOLEH [MENENANGKAN]")]),
 (63.38, ["HATI KITA", (63.90, "DENGAN NASIHAT DIA")]),
 (64.76, ["MAKA ORANG ITU", (65.90, "YANG KITA BOLEH"), (66.66, "AMBIL NASIHAT")]),
 (67.94, ["INGAT", (68.46, "[TIGA NASIHAT] NI")]),
 (69.56, ["PANDUAN NI", (70.60, "APABILA KITA")]),
 (71.20, ["MENERIMA [UJIAN]"]),
 (72.12, ["ASSALAMUALAIKUM", (72.84, "WARAHMATULLAHI"), (73.36, "WABARAKATUH")]),
]
TAG = (e(1.00), e(5.90))  # "Di Quba'" (speaker's own words, spelling confirmed by the user)

# ---------------------------------------------------------------- vector helpers (Playful Vector Explainer)
NAVY, CORAL, TEAL, SUN, SKY, CREAM, PLUM, WOOD, SKIN = "#1E2A4A", "#FF6B5B", "#2BB3A3", "#FFC93C", "#8EC5FF", "#FFF8EC", "#7A5CFA", "#C98B5B", "#E9B98F"
SW = 6
MOUTH = {"neutral": "M-12 14 L12 14", "smile": "M-14 9 Q0 24 14 9", "sad": "M-13 21 Q0 8 13 21",
         "grin": "M-17 7 Q0 32 17 7 Z"}
def person(pid, color, mouth="neutral", arms=False, label=None):
    """geometric person, origin = feet centre. ~200 tall."""
    m = MOUTH[mouth]; mfill = NAVY if mouth == "grin" else "none"
    a = ""
    if arms:
        a = (f'<g id="{pid}-arms" opacity="0"><path d="M-40 -80 L-92 -112" stroke="{NAVY}" stroke-width="{SW+10}" stroke-linecap="round"/>'
             f'<path d="M40 -80 L92 -112" stroke="{NAVY}" stroke-width="{SW+10}" stroke-linecap="round"/>'
             f'<circle cx="-98" cy="-116" r="13" fill="{SKIN}" stroke="{NAVY}" stroke-width="5"/><circle cx="98" cy="-116" r="13" fill="{SKIN}" stroke="{NAVY}" stroke-width="5"/>'
             f'<text x="0" y="-215" class="q" text-anchor="middle">?</text></g>')
    lab = f'<text x="0" y="44" class="lbl" text-anchor="middle">{label}</text>' if label else ""
    return (f'<g id="{pid}">{a}<path d="M-55 0 L-48 -110 Q0 -128 48 -110 L55 0 Z" fill="{color}" stroke="{NAVY}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<g transform="translate(0,-160)"><circle r="38" fill="{SKIN}" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<circle cx="-13" cy="-4" r="4.5" fill="{NAVY}"/><circle cx="13" cy="-4" r="4.5" fill="{NAVY}"/>'
            f'<path id="{pid}-mouth" d="{m}" fill="{mfill}" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/></g>{lab}</g>')

def paper(pid, label_ids=("SEKOLAH",), w=270, h=300):
    rows = "".join(f'<rect x="{-w/2+30}" y="{-h/2+120+i*56}" width="{w-110}" height="10" rx="5" fill="#D6DCE8"/>'
                   f'<text x="{w/2-40}" y="{-h/2+134+i*56}" class="q">?</text>' for i in range(3))
    labs = "".join(f'<text id="{pid}-lab{i}" x="0" y="{-h/2+84}" class="plab" text-anchor="middle" opacity="{1 if i==0 else 0}">{t}</text>'
                   for i, t in enumerate(label_ids))
    return (f'<g id="{pid}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="#fff" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="46" rx="16" fill="{CORAL}" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<text x="0" y="{-h/2+33}" class="phead" text-anchor="middle">UJIAN</text>{labs}{rows}</g>')

def key_sheet(pid, blur=None):
    flt = f' filter="url(#{blur})"' if blur else ""
    ticks = "".join(f'<path d="M-44 {-22+i*38} l12 12 l22 -24" stroke="{TEAL}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<rect x="0" y="{-20+i*38}" width="44" height="9" rx="4.5" fill="#BFE9E2"/>' for i in range(3))
    return (f'<g id="{pid}"{flt}><rect x="-75" y="-95" width="150" height="190" rx="14" fill="#E8FFF6" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<text x="0" y="-55" class="khead" text-anchor="middle">SKEMA</text>{ticks}</g>')

def desk(pid):
    return (f'<g id="{pid}"><rect x="-110" y="-70" width="220" height="74" rx="10" fill="{WOOD}" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<rect x="-92" y="4" width="16" height="40" fill="{WOOD}" stroke="{NAVY}" stroke-width="{SW}"/><rect x="76" y="4" width="16" height="40" fill="{WOOD}" stroke="{NAVY}" stroke-width="{SW}"/></g>')

def megaphone(pid, s=1.0):
    return (f'<g transform="scale({s})"><g id="{pid}"><rect x="-58" y="-26" width="40" height="52" rx="8" fill="{SUN}" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<path d="M-18 -26 L70 -68 L70 68 L-18 26 Z" fill="{CORAL}" stroke="{NAVY}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<rect x="-46" y="26" width="18" height="42" rx="6" fill="{NAVY}"/></g></g>')

def ripples(pid, n=3, r0=60, step=40, ang=50):
    import math
    out = []
    for i in range(n):
        r = r0 + i * step; a = math.radians(ang)
        x1, y1 = r * math.cos(-a), r * math.sin(-a); x2, y2 = r * math.cos(a), r * math.sin(a)
        out.append(f'<path class="{pid}-rp" id="{pid}-r{i}" d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{CORAL}" stroke-width="8" stroke-linecap="round" opacity="0"/>')
    return f'<g id="{pid}">' + "".join(out) + '</g>'

def arch(pid, glow):
    rays = "".join(f'<rect x="-6" y="-250" width="12" height="70" rx="6" fill="{SUN}" transform="rotate({a})" opacity="0.75"/>' for a in range(-80, 81, 20))
    return (f'<g id="{pid}"><g transform="translate(0,-30)"><g id="{pid}-rays">{rays}</g></g>'
            f'<path d="M-95 130 L-95 -10 Q-95 -112 0 -160 Q95 -112 95 -10 L95 130 Z" fill="url(#{glow})" stroke="{NAVY}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M-60 130 L-60 0 Q-60 -72 0 -108 Q60 -72 60 0 L60 130" fill="none" stroke="#fff" stroke-width="5" opacity="0.8"/></g>')

def heart(pid, s=1.0):
    return (f'<g transform="scale({s})"><g id="{pid}"><path d="M0 40 C-70 -10 -60 -70 -20 -70 C-5 -70 0 -58 0 -50 C0 -58 5 -70 20 -70 C60 -70 70 -10 0 40 Z" '
            f'fill="{CORAL}" stroke="{NAVY}" stroke-width="{SW}" stroke-linejoin="round"/></g></g>')

def card(cid, inner, title_html, start, dur):
    return (f'<div id="{cid}" class="clip scene" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="2">'
            f'<div class="card"><div class="title">{title_html}</div>'
            f'<svg viewBox="0 0 960 560" width="948" height="553"><defs>'
            f'<filter id="{cid}-blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur id="{cid}-blurfx" stdDeviation="0"/></filter>'
            f'<radialGradient id="{cid}-glow" cx="50%" cy="55%" r="60%"><stop offset="0" stop-color="#FFF6C8"/><stop offset="0.6" stop-color="{SUN}"/><stop offset="1" stop-color="#F7A928"/></radialGradient>'
            f'</defs>{inner}</svg></div></div>')

def badge(n): return f'<span class="num">{n}</span>'

A = []   # gsap lines
def T(sel, frm, to, at):
    A.append(f'      tl.fromTo("{sel}", {frm}, {to}, {at:.2f});')
def TO(sel, to, at):
    A.append(f'      tl.to("{sel}", {to}, {at:.2f});')
POP = '{scale: 0, opacity: 0, transformOrigin: "50% 50%"}', '{scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)"}'
def pop(sel, at): T(sel, POP[0], POP[1], at)
def enter_exit(cid, s, d):
    T(f"#{cid} .card", '{y: -40, scale: 0.92, opacity: 0}', '{y: 0, scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.6)"}', s)
    TO(f"#{cid} .card", '{y: -30, opacity: 0, duration: 0.3, ease: "power2.in"}', s + d - 0.3)

SCENES = []

# ---- Scene 1: kertas ujian -> skema jawapan ada pada pembuat soalan  (src 12.24-25.88)
s, d = e(12.24), round(e(25.88) - e(12.24), 2)
inner = (f'<g transform="translate(200,300)">{paper("s1-paper", ("DI SEKOLAH", "DI UNIVERSITI", "EXAM KITA"))}</g>'
         f'<path id="s1-arrow" d="M330 250 C 420 170, 520 170, 600 230" fill="none" stroke="{NAVY}" stroke-width="6" stroke-dasharray="14 12" stroke-linecap="round" opacity="0"/>'
         f'<g transform="translate(720,470)">{person("s1-t", TEAL, "smile", label=None)}</g>'
         f'<g transform="translate(720,470)">{desk("s1-desk")}</g>'
         f'<text x="640" y="548" class="lbl" text-anchor="middle">PEMBUAT SOALAN</text>'
         f'<g transform="translate(480,270)"><g id="s1-keymove">{key_sheet("s1-key")}</g></g>')
SCENES.append(card("s1", inner, f'{badge(1)}<span>Kembali pada Allah</span>', s, d))
enter_exit("s1", s, d)
pop("#s1-paper", s + 0.25); pop("#s1-t", s + 0.45); pop("#s1-desk", s + 0.45)
pop("#s1-key", e(15.38))                                                       # "skema jawapan"
T("#s1-keymove", '{x: 0, y: 0, scale: 1}', '{x: 125, y: 95, scale: 0.5, duration: 0.9, ease: "power2.inOut"}', e(16.86))  # "pembuat soalan"
for i, (at_in, at_out) in enumerate([(None, 19.82), (19.82, 22.86), (22.86, None)]):
    if at_in: T(f"#s1-paper-lab{i}", '{opacity: 0, y: 10}', '{opacity: 1, y: 0, duration: 0.25}', e(at_in))
    if at_out: TO(f"#s1-paper-lab{i}", '{opacity: 0, duration: 0.2}', e(at_out) - 0.2)
A.append(f'      tl.to("#s1-paper", {{rotation: 5, transformOrigin: "50% 50%", duration: 0.09, yoyo: true, repeat: 5, ease: "sine.inOut"}}, {e(23.84):.2f});')  # "exam kita"
T("#s1-arrow", '{opacity: 0, strokeDashoffset: 260}', '{opacity: 1, strokeDashoffset: 0, duration: 0.8, ease: "power1.out"}', e(25.10))  # "daripada cikgu"
A.append(f'      tl.to("#s1-keymove", {{scale: 0.6, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut"}}, {e(25.10):.2f});')

# ---- Scene 2: semakin dekat, semakin jelas -> dekatlah dengan Allah  (src 26.00-40.76)
s, d = e(26.00), round(e(40.76) - e(26.00), 2)
inner = (f'<path d="M80 470 L880 470" stroke="#D6DCE8" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 22"/>'
         f'<g transform="translate(760,470)"><g id="s2-teach">{person("s2-t", TEAL, "smile")}</g></g>'
         f'<g transform="translate(760,340)"><g id="s2-arch" opacity="0">{arch("s2-a", "s2-glow")}</g></g>'
         f'<g transform="translate(760,185)"><g id="s2-keywrap"><g filter="url(#s2-blur)">{key_sheet("s2-key")}</g></g></g>'
         f'<g transform="translate(150,470)"><g id="s2-me">{person("s2-p", CORAL, "neutral")}'
         f'<text id="s2-lab" x="0" y="-222" class="lbl" text-anchor="middle" opacity="0">UJIAN HIDUP</text></g></g>'
         '')
SCENES.append(card("s2", inner, f'<span class="tstack"><span id="s2-t1">Skema jawapan</span><span id="s2-t2" style="opacity:0">Dekat dengan Allah</span></span>', s, d))
enter_exit("s2", s, d)
pop("#s2-me", s + 0.25); pop("#s2-teach", s + 0.4)
T("#s2-blurfx", '{attr: {stdDeviation: 9}}', '{attr: {stdDeviation: 9}, duration: 0.01}', s)
T("#s2-keywrap", '{scale: 0, opacity: 0, transformOrigin: "50% 50%"}', '{scale: 0.8, opacity: 1, duration: 0.35, ease: "back.out(2)"}', e(27.66))  # "skema jawapan"
A.append(f'      tl.to("#s2-keywrap", {{rotation: 8, transformOrigin: "50% 50%", duration: 0.12, yoyo: true, repeat: 3}}, {e(29.22):.2f});')  # "hint hint"
T("#s2-me", '{x: 0}', '{x: 400, duration: 1.4, ease: "power2.inOut"}', e(30.20))                # "mesti kena dekat"
T("#s2-blurfx", '{attr: {stdDeviation: 9}}', '{attr: {stdDeviation: 0}, duration: 1.4, ease: "power2.inOut"}', e(30.20))
# "dengan Allah": cikgu -> gerbang bercahaya (simbol, tiada rupa)
TO("#s2-teach", '{opacity: 0, scale: 0.6, transformOrigin: "50% 100%", duration: 0.35}', e(31.62))
T("#s2-arch", '{opacity: 0, scale: 0.6, transformOrigin: "50% 80%"}', '{opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)"}', e(31.72))
# "ujian hidup kita": back to the start of the path, label on paper changes, answer blurred again
TO("#s2-me", '{x: 0, duration: 0.6, ease: "power2.inOut"}', e(33.58))
TO("#s2-blurfx", '{attr: {stdDeviation: 9}, duration: 0.6}', e(33.58))
T("#s2-lab", '{opacity: 0, y: 10}', '{opacity: 1, y: 0, duration: 0.25}', e(33.58))
T("#s2-a-rays", '{rotation: 0, svgOrigin: "0 0"}', '{rotation: 40, duration: ' + f'{e(40.76)-e(31.72):.2f}' + ', ease: "none"}', e(31.72))
# "maka nak dapat jawapan hidup kita ... hanya pada Allah, dekatlah dengan Allah": walk closer, answer becomes clear
T("#s2-me", '{x: 0}', '{x: 370, duration: ' + f'{e(40.36)-e(36.14):.2f}' + ', ease: "sine.inOut"}', e(36.14))
T("#s2-blurfx", '{attr: {stdDeviation: 9}}', '{attr: {stdDeviation: 0}, duration: ' + f'{e(40.36)-e(36.14):.2f}' + ', ease: "sine.inOut"}', e(36.14))
A.append(f'      tl.to("#s2-arch", {{scale: 1.08, transformOrigin: "50% 80%", duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut"}}, {e(40.04):.2f});')
T("#s2-t1", '{opacity: 1}', '{opacity: 0, duration: 0.2}', e(31.52))
T("#s2-t2", '{opacity: 0}', '{opacity: 1, duration: 0.25}', e(31.72))

# ---- Scene 3: jangan sebar umumkan  (src 41.18-45.60)
s, d = e(41.18), round(e(46.26) - e(41.18), 2)
inner = (f'<g transform="translate(250,300)">{megaphone("s3-mega", 1.3)}</g>'
         f'<g transform="translate(250,300)">{ripples("s3-rip", 3, 130, 50, 45)}</g>'
         f'<g id="s3-b1" transform="translate(690,170)"><g id="s3-b1i"><rect x="-150" y="-44" width="300" height="88" rx="44" fill="#fff" stroke="{NAVY}" stroke-width="{SW}"/>'
         f'<text x="0" y="12" class="bub" text-anchor="middle">AKU DIUJI…</text></g></g>'
         f'<g id="s3-b2" transform="translate(700,400)"><g id="s3-b2i"><rect x="-200" y="-44" width="400" height="88" rx="44" fill="#fff" stroke="{NAVY}" stroke-width="{SW}"/>'
         f'<text x="0" y="12" class="bub" text-anchor="middle">TAK CUKUP DUIT…</text></g></g>'
         f'<g transform="translate(270,300)"><g id="s3-mute" opacity="0"><circle r="120" fill="none" stroke="{NAVY}" stroke-width="16"/>'
         f'<path d="M-85 -85 L85 85" stroke="{NAVY}" stroke-width="16" stroke-linecap="round"/></g></g>')
SCENES.append(card("s3", inner, f'{badge(2)}<span>Jangan sebar umumkan</span>', s, d))
enter_exit("s3", s, d)
pop("#s3-mega", s + 0.2)
for i in range(3):
    A.append(f'      tl.fromTo("#s3-rip-r{i}", {{opacity: 0, scale: 0.7, svgOrigin: "0 0"}}, {{opacity: 1, scale: 1.1, duration: 0.5, repeat: 3, ease: "power1.out"}}, {e(42.52)+i*0.15:.2f});')
T("#s3-b1i", '{scale: 0, opacity: 0, x: -200, transformOrigin: "50% 50%"}', '{scale: 1, opacity: 1, x: 0, duration: 0.45, ease: "back.out(1.8)"}', e(43.42))
T("#s3-b2i", '{scale: 0, opacity: 0, x: -200, transformOrigin: "50% 50%"}', '{scale: 1, opacity: 1, x: 0, duration: 0.45, ease: "back.out(1.8)"}', e(44.20))
# shrink back + mute
for i in range(3):
    TO(f"#s3-rip-r{i}", '{opacity: 0, scale: 0.4, svgOrigin: "0 0", duration: 0.3}', e(45.00))
TO("#s3-b1i", '{scale: 0, x: -280, opacity: 0, duration: 0.35, ease: "power2.in"}', e(45.00))
TO("#s3-b2i", '{scale: 0, x: -280, opacity: 0, duration: 0.35, ease: "power2.in"}', e(45.05))
T("#s3-mute", '{opacity: 0, scale: 1.6, transformOrigin: "50% 50%"}', '{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}', e(45.20))

# ---- Scene 4: dua kemungkinan  (src 49.90-56.24)
s, d = e(49.90), round(e(56.24) - e(49.90), 2)
inner = (f'<g transform="translate(480,130) rotate(90)">{megaphone("s4-mega", 0.8)}</g>'
         f'<g transform="translate(480,130) rotate(90)">{ripples("s4-rip", 3, 90, 40, 60)}</g>'
         f'<g transform="translate(240,470)">{person("s4-f", TEAL, "sad", arms=True, label="SAHABAT · SEDIH")}'
         f'<path id="s4-tear" d="M24 -150 q8 14 0 20 q-8 -6 0 -20 Z" fill="{SKY}" stroke="{NAVY}" stroke-width="3" opacity="0"/></g>'
         f'<g transform="translate(720,470)">{person("s4-m", PLUM, "grin", label="MUSUH · GEMBIRA")}</g>'
         f'<g transform="translate(720,280)"><g id="s4-spark" opacity="0">'
         + "".join(f'<path d="M{x} {y} l6 -14 l6 14 l14 6 l-14 6 l-6 14 l-6 -14 l-14 -6 Z" fill="{SUN}" stroke="{NAVY}" stroke-width="3"/>' for x, y in [(-110, -40), (90, -60), (110, 30)])
         + '</g></g>')
SCENES.append(card("s4", inner, f'<span>Dua kemungkinan</span>', s, d))
enter_exit("s4", s, d)
pop("#s4-mega", s + 0.2)
for i in range(3):
    A.append(f'      tl.fromTo("#s4-rip-r{i}", {{opacity: 0, scale: 0.7, svgOrigin: "0 0"}}, {{opacity: 1, scale: 1.15, duration: 0.6, repeat: 6, ease: "power1.out"}}, {s+0.3+i*0.18:.2f});')
pop("#s4-f", e(52.34))                                                                # "sahabat kita sedih"
T("#s4-tear", '{opacity: 1, y: 0}', '{y: 60, opacity: 0, duration: 0.9, repeat: 1, ease: "power1.in", immediateRender: false}', e(52.90))
T("#s4-f-arms", '{opacity: 0, y: 25}', '{opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)"}', e(53.56))  # "tak boleh nak bantu" (shrug, empty hands)
pop("#s4-m", e(55.24))                                                                # "musuh kita"
A.append(f'      tl.to("#s4-m", {{y: -18, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.out"}}, {e(55.76):.2f});')  # "gembira"
T("#s4-spark", '{opacity: 0, scale: 0.5, transformOrigin: "50% 50%"}', '{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}', e(55.76))

# ---- Scene 5: orang yang boleh dipercayai, hati jadi tenang  (src 57.00-67.26)
JAG = "0,0 20,0 30,-26 40,30 50,-36 60,32 70,-20 80,0 100,0 110,-22 120,26 130,-14 140,0 160,0"
CALM = "0,0 20,0 30,-4 40,4 50,-5 60,5 70,-3 80,0 100,0 110,-3 120,3 130,-2 140,0 160,0"
s, d = e(57.00), round(e(67.26) - e(57.00), 2)
inner = (f'<g transform="translate(180,480)">{person("s5-me", CORAL, "sad", label="KITA")}</g>'
         f'<g transform="translate(730,480)">{person("s5-tr", TEAL, "smile", label="DIPERCAYAI")}</g>'
         f'<rect id="s5-tube" x="250" y="345" width="410" height="44" rx="22" fill="#EEF4FF" stroke="{NAVY}" stroke-width="{SW}" opacity="0"/>'
         f'<g transform="translate(640,367)"><g id="s5-bub" opacity="0"><rect x="-34" y="-18" width="68" height="36" rx="18" fill="#fff" stroke="{NAVY}" stroke-width="4"/>'
         f'<path d="M0 10 C-14 0 -12 -12 -4 -12 C-1 -12 0 -9 0 -7 C0 -9 1 -12 4 -12 C12 -12 14 0 0 10 Z" fill="{CORAL}"/></g></g>'
         f'<g transform="translate(480,170)"><g id="s5-heartg">{heart("s5-heart", 1.15)}'
         f'<polyline id="s5-ekg" transform="translate(-80,-25)" points="{JAG}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/></g></g>')
SCENES.append(card("s5", inner, f'{badge(3)}<span>Orang yang boleh dipercayai</span>', s, d))
enter_exit("s5", s, d)
pop("#s5-me", s + 0.2)
pop("#s5-tr", e(59.46))                                                               # "orang yang kita boleh percayai"
T("#s5-tube", '{opacity: 0, scaleX: 0, transformOrigin: "0% 50%"}', '{opacity: 1, scaleX: 1, duration: 0.5, ease: "power2.out"}', e(60.54))
pop("#s5-heartg", e(62.78))                                                           # "menenangkan hati"
A.append(f'      tl.fromTo("#s5-ekg", {{attr: {{points: "{JAG}"}}}}, {{attr: {{points: "{CALM}"}}, duration: 1.8, ease: "sine.inOut"}}, {e(62.78)+0.3:.2f});')
A.append(f'      tl.to("#s5-heartg", {{scale: 1.08, transformOrigin: "50% 50%", duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut"}}, {e(63.38):.2f});')
T("#s5-bub", '{opacity: 0, x: 0}', '{opacity: 1, x: -370, duration: 1.2, ease: "power1.inOut"}', e(64.14))  # "nasihat dia"
A.append(f'      tl.set("#s5-me-mouth", {{attr: {{d: "{MOUTH["smile"]}"}}}}, {e(64.14)+1.2:.2f});')
TO("#s5-bub", '{opacity: 0, duration: 0.25}', e(64.14) + 1.3)

# ---- Scene 6: ingat tiga nasihat ni  (src 67.94-72.10)
s, d = e(67.94), round(e(72.10) - e(67.94), 2)
def row(i, icon, text):
    y = 100 + i * 165
    return (f'<g transform="translate(0,{y})"><g id="s6-r{i}"><g transform="translate(110,0)">{icon}</g>'
            f'<text x="235" y="12" class="rowt">{text}</text>'
            f'<g transform="translate(860,0)"><g id="s6-c{i}"><circle r="34" fill="{TEAL}" stroke="{NAVY}" stroke-width="{SW}"/>'
            f'<path d="M-15 0 l10 11 l20 -22" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g></g></g>')
ic1 = f'<g transform="scale(0.42) translate(0,40)">{arch("s6-a", "s6-glow")}</g>'
ic2 = (f'<g transform="translate(-10,0)">{megaphone("s6-m", 0.62)}</g><g><circle r="62" fill="none" stroke="{NAVY}" stroke-width="9"/>'
       f'<path d="M-44 -44 L44 44" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/></g>')
ic3 = (f'<g transform="translate(-36,48) scale(0.42)">{person("s6-p1", CORAL, "smile")}</g><g transform="translate(36,48) scale(0.42)">{person("s6-p2", TEAL, "smile")}</g>'
       f'<path d="M-14 -8 L14 -8" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>')
inner = row(0, ic1, "Kembali pada Allah") + row(1, ic2, "Jangan sebar umumkan") + row(2, ic3, "Orang yang boleh dipercayai")
SCENES.append(card("s6", inner, f'<span>Tiga nasihat</span>', s, d))
enter_exit("s6", s, d)
for i in range(3):
    T(f"#s6-r{i}", '{opacity: 0, x: -60}', '{opacity: 1, x: 0, duration: 0.35, ease: "power2.out"}', e(68.46) + i * 0.35)
    pop(f"#s6-c{i}", e(68.46) + i * 0.35 + 0.3)

# ---------------------------------------------------------------- captions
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

caps = []
for k, (ss, lines) in enumerate(CAPS):
    s0 = e(ss); s1 = e(CAPS[k + 1][0]) if k + 1 < len(CAPS) else TOTAL
    inner = ""
    for j, ln in enumerate(lines):
        t, txt = (ss, ln) if isinstance(ln, str) else ln
        inner += f'<div class="ln l{j}">{render_text(txt)}</div>'
        A.append(f'      tl.fromTo("#c{k} .l{j}", {{scale: 0.78, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.16, ease: "back.out(2.2)"}}, {e(t):.2f});')
    caps.append(f'      <div id="c{k}" class="clip cap" data-layout-allow-safe-zone data-layout-allow-on-face data-start="{s0:.2f}" data-duration="{s1-s0:.2f}" data-track-index="1"><div class="cap-in">{inner}</div></div>')

A.append(f'      tl.fromTo("#tag", {{y: -24, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.3, ease: "power2.out"}}, {TAG[0]:.2f});')
A.append(f'      tl.to("#tag", {{opacity: 0, duration: 0.25}}, {TAG[1]-0.25:.2f});')

vids = [f'      <video id="v{k}" class="clip seg" src="footage_voiceclean.mp4" playsinline data-start="{es:.2f}" data-duration="{d:.2f}" data-media-start="{ss:.2f}" data-track-index="0" data-has-audio="true" data-layout-allow-overflow style="transform: scale({sc}); transform-origin: 50% 32%;"></video>'
        for k, (es, ss, d, sc) in enumerate(SEGS)]
auds = [f'      <audio id="a{k}" src="footage_voiceclean.mp4" data-start="{es:.2f}" data-duration="{d:.2f}" data-media-start="{ss:.2f}" data-track-index="4" data-volume="1"></audio>'
        for k, (es, ss, d, sc) in enumerate(SEGS)]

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
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .cap {{ position: absolute; left: 40px; right: 40px; top: 1300px; height: 270px; display: flex; align-items: center; justify-content: center; z-index: 5; }}
      .cap-in {{ text-align: center; font-weight: 900; font-size: 64px; line-height: 1.1; color: #fff; letter-spacing: 0.3px;
                 -webkit-text-stroke: 10px #000; paint-order: stroke fill; text-shadow: 0 6px 18px rgba(0,0,0,0.55); }}
      .ln {{ display: block; white-space: nowrap; }}
      .hl {{ color: #FFD21F; display: inline-block; }}
      .scene {{ position: absolute; left: 132px; top: 300px; width: 960px; z-index: 6; transform: scale(0.85); transform-origin: 0 0; }}
      .card {{ width: 960px; background: {CREAM}; border: 6px solid {NAVY}; border-radius: 40px; overflow: hidden;
               box-shadow: 0 14px 0 rgba(30,42,74,0.9), 0 24px 40px rgba(0,0,0,0.25); }}
      .card svg {{ display: block; }}
      .title {{ display: flex; align-items: center; gap: 18px; padding: 26px 34px 0; font-weight: 800; font-size: 46px; color: {NAVY}; }}
      .tstack {{ display: grid; }} .tstack > span {{ grid-area: 1 / 1; }}
      .num {{ width: 64px; height: 64px; border-radius: 50%; background: {CORAL}; color: #fff; border: 5px solid {NAVY};
              display: inline-flex; align-items: center; justify-content: center; font-weight: 900; font-size: 36px; flex: none; }}
      svg text {{ font-family: "Montserrat", sans-serif; }}
      .lbl {{ font-weight: 800; font-size: 32px; fill: {NAVY}; letter-spacing: 1px; }}
      .phead {{ font-weight: 900; font-size: 30px; fill: #fff; letter-spacing: 2px; }}
      .plab {{ font-weight: 800; font-size: 28px; fill: {NAVY}; }}
      .q {{ font-weight: 900; font-size: 34px; fill: {CORAL}; }}
      .khead {{ font-weight: 900; font-size: 28px; fill: {TEAL}; letter-spacing: 2px; }}
      .bub {{ font-weight: 900; font-size: 38px; fill: {NAVY}; }}
      .rowt {{ font-weight: 800; font-size: 34px; fill: {NAVY}; }}
      #tag {{ position: absolute; top: 330px; left: 0; right: 0; display: flex; justify-content: center; z-index: 6; }}
      #tag .pill {{ display: flex; align-items: center; gap: 14px; padding: 16px 30px 16px 24px; border-radius: 999px;
                   background: rgba(0,0,0,0.55); color: #fff; font-weight: 800; font-size: 46px; }}
      #tag svg {{ width: 42px; height: 42px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
{chr(10).join(caps)}
{chr(10).join("      " + sc for sc in SCENES)}
      <audio id="music" src="assets/music_sad.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="3" data-volume="1"></audio>
      <div id="tag" class="clip" data-start="{TAG[0]:.2f}" data-duration="{TAG[1]-TAG[0]:.2f}" data-track-index="7">
        <div class="pill"><svg viewBox="0 0 24 24"><path fill="#FFD21F" d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>Di Quba'</div>
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(A)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page)
print("total", TOTAL, "captions", len(CAPS), "scenes", [(round(float(x.split('data-start="')[1].split('"')[0]),2)) for x in SCENES])
