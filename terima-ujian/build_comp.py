# Generates index.html for the "Terima Ujian" edit (Scrapbook Documentary).
# All TL times below are EDIT times; src() converts source (original .mov) times.
# TikTok safe zones: captions sit at y 1215-1415 (clear of the bottom UI) and leave the right-side button column;
# all scrapbook graphics are shifted 40 px down, away from the top tab bar.
import sys, json, html, random
OUT = sys.argv[1]
TX = sys.argv[2] if len(sys.argv) > 2 else "transcript_asal.json"
VIDEO = sys.argv[3] if len(sys.argv) > 3 else "footage_copy.mp4"

# footage segments (source in/out) and punch-in scale; cuts C1..C3 + tail trim C4
# v2: no pause cuts (all speech kept); only the tail after the salam is trimmed. No punch-in needed.
SEGS = [(0.00, 74.20, 1.00)]
def e(t):
    """source time -> edit time (a time inside a removed gap snaps to the next segment start)"""
    acc = 0.0
    for a, b, _ in SEGS:
        if t < a: return acc
        if t <= b: return acc + t - a
        acc += b - a
    return acc
TOTAL = round(sum(b - a for a, b, _ in SEGS), 2)

# ---------- captions ----------
words = [w for s in json.load(open(TX)) for w in s["words"]]
words = [w for w in words if any(a <= w["s"] < b for a, b, _ in SEGS)]
FIX = {"kubak": "Quba'", "hin-hin": "hint-hint"}
toks = []
for w in words:
    t = w["w"].strip()
    if FIX.get(t.lower()): t = FIX[t.lower()]
    if t.startswith("-") and toks: toks[-1]["t"] += t; toks[-1]["end"] = w["e"]; continue
    if t.lower().startswith("uji") and toks and toks[-1]["t"].lower() == "di":
        toks[-1]["t"] = "di" + t; toks[-1]["end"] = w["e"]; continue
    toks.append({"t": t, "s": w["s"], "end": w["e"]})
for x in toks:
    if FIX.get(x["t"].lower().strip(",.?")): x["t"] = FIX[x["t"].lower().strip(",.?")] + ("," if x["t"].endswith(",") else "")
HL = {"hint-hint", "quba'", "ujian", "kembali", "skema", "jawapan", "pembuat", "soalan", "cikgu", "dekat", "dekatlah",
      "sebar", "umumkan", "dua", "kemungkinan", "sedih", "gembira", "percayai", "menenangkan", "tiga", "hidup", "nasihat"}
# caption phrases, in order (verbatim words; matched against the transcript tokens)
PHRASES = """Assalamualaikum, | hari ni saya | berada di Quba' | dan Alhamdulillah | semua ramai orang | sebab ni umrah | musim sejuk | ok, | hari ni saya |
nak kongsikan bahawa | panduan ulama | orang-orang soleh | apabila menerima ujian | daripada Allah | yang pertama | kembali pada Allah, | sebab apa? |
ingat kata kunci ni, | skema jawapan | daripada pembuat soalan, | di sekolah kita diuji, | di sekolah | di universiti kita diuji, | jadi | ujian kita, |
exam kita | skema jawapan | daripada cikgu, | betul? | so semakin kita | nak dapat | skema jawapan, | hint-hint | jawapan tu, | mesti kena dekat | dengan cikgu |
dengan Allah, | skema | ujian hidup kita, | skema jawapan | yang ada dengan Allah, | maka nak dapat | jawapan hidup kita, | ujian kita ni, | jawapan ni |
hanya pada Allah, | dekatlah dengan Allah, | yang kedua | jangan kita | sebar umumkan | aku diuji, | aku tak cukup duit | semua ni | sebab apa? |
apabila kita diuji | dan kita | sebar umumkan, | kita beritahu | orang lain | ada dua kemungkinan | yang pertama, | sahabat kita sedih |
sebab tak boleh | nak bantu, | yang kedua | musuh kita gembira, | dan yang ketiga | ialah, | kalau kita ada | orang yang kita | boleh percayai |
ada orang yang | boleh menenangkan | hati kita | dengan nasihat dia, | maka orang itu | yang kita boleh | ambil nasihat | ok, |
ingat tiga nasihat ni | panduan ni, | apabila kita | menerima ujian, | assalamualaikum | warahmatullahi | wabarakatuh"""
def norm(x): return x.lower().strip(",.?! ")
cards, i = [], 0
for ph in [p.strip() for p in PHRASES.replace("\n", " ").split("|")]:
    n = len(ph.split())
    got = [norm(t["t"]) for t in toks[i:i + n]]
    assert got == [norm(w) for w in ph.split()], (ph, got)
    cards.append(toks[i:i + n]); i += n
assert i == len(toks), (i, len(toks))
def clean(s): return s.rstrip(",.").upper().replace("?", "?")
cap_html, cap_anim = [], []
for k, c in enumerate(cards):
    s = e(c[0]["s"]); en = e(cards[k + 1][0]["s"]) if k + 1 < len(cards) else min(TOTAL, e(c[-1]["end"]) + 0.4)
    if en - s < 0.15: en = s + 0.15
    parts = []
    for x in c:
        w = clean(x["t"])
        core = w.lower().rstrip("?")
        parts.append(f'<span class="hl">{html.escape(w)}</span>' if core in HL else html.escape(w))
    cap_html.append(f'      <div id="c{k}" class="clip cap" data-start="{s:.2f}" data-duration="{en - s:.2f}" data-track-index="1"><div class="cap-in">{" ".join(parts)}</div></div>')
    cap_anim.append(f'      tl.fromTo("#c{k} .cap-in", {{y: 14, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.14, ease: "power2.out"}}, {s:.2f});')

# ---------- torn-edge polygons ----------
rnd = random.Random(11)
def torn(edges="tblr", amp=2.2, n=26):
    pts = []
    def jag(i): return rnd.uniform(0, amp) if True else 0
    for i in range(n + 1):  # top
        x = 100 * i / n; pts.append((x, jag(i) if "t" in edges else 0))
    for i in range(1, n + 1):  # right
        y = 100 * i / n; pts.append((100 - (jag(i) if "r" in edges else 0), y))
    for i in range(1, n + 1):  # bottom
        x = 100 - 100 * i / n; pts.append((x, 100 - (jag(i) if "b" in edges else 0)))
    for i in range(1, n):  # left
        y = 100 - 100 * i / n; pts.append(((jag(i) if "l" in edges else 0), y))
    return "polygon(" + ",".join(f"{x:.1f}% {y:.1f}%" for x, y in pts) + ")"

def paper(id_, x, y, w, h, rot, inner, edges="tblr", tape="t", cls=""):
    tapes = ""
    if "t" in tape: tapes += f'<div class="tape" style="left:{w/2-65:.0f}px;top:-16px;transform:rotate({rnd.uniform(-7,7):.1f}deg)"></div>'
    if "l" in tape: tapes += f'<div class="tape" style="left:-40px;top:14px;transform:rotate(-38deg)"></div>'
    if "r" in tape: tapes += f'<div class="tape" style="right:-40px;top:14px;transform:rotate(38deg)"></div>'
    return (f'<div id="{id_}" class="pp {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div class="sheet" style="clip-path:{torn(edges)}">{inner}</div>{tapes}</div>')

# ---------- scrapbook pieces ----------
loc = paper("loc", 70, 150, 470, 150, -3,
    '<div class="tw" style="font-size:52px;margin:22px 0 0 28px">MASJID QUBA\'</div>'
    '<div class="hand red" style="font-size:50px;margin:-4px 0 0 30px">Madinah</div>', tape="t")

ROWS = ["Kembali pada Allah", "Jangan sebar umumkan", "Ambil nasihat orang<br>yang boleh dipercayai"]
rows = "".join(f'<div class="row r{i}"><div class="box"></div><div class="num">{i+1}.</div><div class="rt hand"><span class="w">{t}</span></div>'
               f'<svg class="tick" viewBox="0 0 60 60"><path class="draw" d="M8 32 C14 38 18 44 22 50 C30 34 40 20 54 8"/></svg></div>' for i, t in enumerate(ROWS))
checklist = paper("list", 30, 118, 470, 440, -2,
    '<div class="hand" style="font-size:44px;line-height:1.0;margin:26px 26px 6px 30px">Panduan bila<br>menerima <u>ujian</u>:</div>' + rows,
    edges="blr", tape="t")

exam = paper("exam", 730, 120, 300, 380, 5,
    '<div class="tw ex" style="font-size:66px;margin:26px 0 0 30px">EXAM</div>'
    '<div class="rule" style="top:120px"></div><div class="rule" style="top:170px"></div><div class="rule" style="top:220px"></div><div class="rule" style="top:270px"></div><div class="rule" style="top:320px"></div>'
    '<div class="hand ink2" style="position:absolute;left:30px;top:122px;font-size:36px">1. ________ ?</div>'
    '<div class="hand ink2" style="position:absolute;left:30px;top:222px;font-size:36px">2. ________ ?</div>'
    '<div class="stamp s1">SEKOLAH</div><div class="stamp s2">UNIVERSITI</div>', edges="tbr", tape="r")
skema = paper("skema", 640, 230, 300, 170, -6,
    '<div class="tw" style="font-size:38px;margin:26px 0 0 24px;line-height:1.05">SKEMA<br>JAWAPAN</div>'
    '<div class="hand red" style="position:absolute;right:22px;top:30px;font-size:62px">&#10003;</div>', edges="tblr", tape="t")

note = paper("note", 590, 150, 400, 190, -4,
    '<div class="hand" style="font-size:50px;line-height:1.0;margin:30px 0 0 30px"><span class="w">&ldquo;Aku diuji, aku tak<br>cukup duit&hellip;&rdquo;</span></div>', edges="tblr", tape="t", cls="top")

def person(face):
    # simple ink portrait cutout (head + shoulders) with a drawn expression
    mouth = {"sad": "M38 62 Q50 52 62 62", "happy": "M34 56 Q50 74 66 56", "calm": "M38 60 Q50 66 62 60"}[face]
    brow = ('<path d="M33 34 L43 38 M67 34 L57 38" />' if face == "happy" else
            '<path d="M33 38 L43 34 M67 38 L57 34" />' if face == "sad" else "")
    tear = '<path d="M40 48 Q38 54 40 56 Q42 54 40 48" fill="#3b6ea5" stroke="#3b6ea5"/>' if face == "sad" else ""
    return (f'<svg viewBox="0 0 100 110" class="face"><g fill="none" stroke="#2b2622" stroke-width="3.2" stroke-linecap="round">'
            f'<circle cx="50" cy="48" r="26"/><circle cx="41" cy="44" r="2.4" fill="#2b2622"/><circle cx="59" cy="44" r="2.4" fill="#2b2622"/>'
            f'{brow}<path d="{mouth}"/>{tear}<path d="M14 108 Q18 80 50 78 Q82 80 86 108"/></g></svg>')
friend = paper("friend", 520, 470, 250, 300, -5,
    person("sad") + '<div class="hand" style="font-size:40px;text-align:center;margin-top:-8px">sahabat: <b>sedih</b></div>'
    '<div class="hand red sub" style="font-size:32px;text-align:center">tak boleh bantu</div>', tape="t", cls="cut")
enemy = paper("enemy", 800, 470, 250, 260, 4,
    person("happy") + '<div class="hand" style="font-size:40px;text-align:center;margin-top:-8px">musuh: <b>gembira</b></div>', tape="t", cls="cut")
trust = paper("trust", 700, 430, 290, 300, 3,
    person("calm") + '<div class="hand" style="font-size:38px;text-align:center;line-height:1.0;margin-top:-6px">orang yang boleh<br>dipercayai</div>', tape="t", cls="cut")

svg = '''<svg id="ink" viewBox="0 0 1080 1920" width="1080" height="1920">
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path id="locArrow" class="draw" stroke="#b23a2e" stroke-width="6" d="M520 300 C640 360 780 470 872 640"/>
    <path id="locHead" class="draw" stroke="#b23a2e" stroke-width="6" d="M846 628 L874 644 L878 612"/>
    <path id="tagLine" class="draw" stroke="#2b2622" stroke-width="4" d="M690 575 C690 590 688 600 686 612"/>
    <line id="gap" x1="150" y1="700" x2="548" y2="500" stroke="#2b2622" stroke-width="5" stroke-dasharray="14 12"/>
    <path id="strike" class="draw" stroke="#b23a2e" stroke-width="9" d="M766 176 C830 182 900 188 968 196"/>
    <path id="under" class="draw" stroke="#b23a2e" stroke-width="5" d="M560 742 C660 748 760 746 860 740"/>
    <path id="forkA" class="draw" stroke="#2b2622" stroke-width="5" d="M790 340 C760 400 700 440 650 480"/>
    <path id="forkB" class="draw" stroke="#2b2622" stroke-width="5" d="M790 340 C820 400 880 440 925 480"/>
    <path id="oneLine" class="draw" stroke="#2b2622" stroke-width="5" stroke-dasharray="1 0" d="M790 300 C782 350 766 400 748 448" stroke-dasharray="1 0"/>
    <path id="jag" class="draw" stroke="#b23a2e" stroke-width="5" d="M470 790 L500 760 L520 810 L545 750 L565 815 L590 755 L610 800 L640 770"/>
    <path id="calm" class="draw" stroke="#3b6ea5" stroke-width="5" d="M470 785 C510 765 540 805 580 785 C620 765 650 805 690 785"/>
  </g>
  <circle id="dot" cx="150" cy="700" r="16" fill="#b23a2e"/>
</svg>'''

labels = '''
<div id="lblSoal" class="lbl hand">pembuat soalan<br><span class="cg">= cikgu</span></div>
<div id="lblKita" class="lbl hand red">kita</div>
<div id="lblHidup" class="lbl hand red">ujian hidup</div>
<div id="lblAllah" class="lbl hand">jawapan hanya pada Allah&hellip;<br><b>dekatlah dengan Allah</b></div>
<div id="n1" class="lbl hand red big">1</div><div id="n2" class="lbl hand red big">2</div>
<div id="copies"><div class="cp" style="left:620px;top:200px"></div><div class="cp" style="left:700px;top:210px"></div><div class="cp" style="left:780px;top:190px"></div><div class="cp" style="left:860px;top:205px"></div></div>
<div id="lblCalm" class="lbl hand blue">menenangkan hati</div>
'''

# ---------- timeline (edit times) ----------
E = e
A = []
def T(s): A.append("      " + s)
# location tag
T(f'tl.fromTo("#loc", {{y: -40, opacity: 0, rotation: -8}}, {{y: 0, opacity: 1, rotation: -3, duration: 0.45, ease: "back.out(1.6)"}}, 0.25);')
T(f'tl.to("#locArrow", {{strokeDashoffset: 0, duration: 0.6, ease: "power1.inOut"}}, {E(1.9):.2f});')
T(f'tl.to("#locHead", {{strokeDashoffset: 0, duration: 0.2}}, {E(2.45):.2f});')
T(f'tl.to(["#loc", "#locArrow", "#locHead"], {{opacity: 0, y: -20, duration: 0.35}}, {E(5.7):.2f});')
# checklist enters on "panduan"
T(f'tl.fromTo("#list", {{x: -520, rotation: -9}}, {{x: 0, rotation: -2, duration: 0.6, ease: "power3.out"}}, {E(8.3):.2f});')
def fill(i, t, dur):
    T(f'tl.to("#list .r{i}", {{opacity: 1, duration: 0.2}}, {t:.2f});')
    T(f'tl.fromTo("#list .r{i} .w", {{clipPath: "inset(0% 100% 0% 0%)"}}, {{clipPath: "inset(0% 0% 0% 0%)", duration: {dur}, ease: "none"}}, {t:.2f});')
    T(f'tl.to("#list .r{i} .tick .draw", {{strokeDashoffset: 0, duration: 0.3, ease: "power2.out"}}, {t + dur + 0.05:.2f});')
fill(0, E(12.42), 0.9)
# point 1: exam paper + answer scheme
T(f'tl.fromTo("#exam", {{y: -60, opacity: 0, rotation: 12}}, {{y: 0, opacity: 1, rotation: 5, duration: 0.5, ease: "back.out(1.4)"}}, {E(14.1):.2f});')
T(f'tl.fromTo("#skema", {{x: 120, y: -40, opacity: 0}}, {{x: -100, y: 170, opacity: 1, rotation: -8, duration: 0.7, ease: "power3.out"}}, {E(15.38):.2f});')
T(f'tl.fromTo("#lblSoal", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3}}, {E(16.80):.2f});')
T(f'tl.to("#tagLine", {{strokeDashoffset: 0, duration: 0.35}}, {E(16.80):.2f});')
T(f'tl.fromTo(".s1", {{scale: 1.8, opacity: 0}}, {{scale: 1, opacity: 0.85, duration: 0.18, ease: "power4.in"}}, {E(17.72):.2f});')
T(f'tl.fromTo(".s2", {{scale: 1.8, opacity: 0}}, {{scale: 1, opacity: 0.85, duration: 0.18, ease: "power4.in"}}, {E(20.18):.2f});')
T(f'tl.fromTo("#lblSoal .cg", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {E(25.40):.2f});')
# distance beat: "semakin kita nak dapat skema jawapan ... mesti kena dekat dengan cikgu"
T(f'tl.fromTo(["#dot", "#lblKita"], {{opacity: 0, scale: 0.4, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}}, {E(26.68):.2f});')
T(f'tl.fromTo("#gap", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {E(26.86):.2f});')
T(f'tl.to("#dot", {{attr: {{cx: 505, cy: 530}}, duration: {E(31.26) - E(27.4):.2f}, ease: "power2.inOut"}}, {E(27.4):.2f});')
T(f'tl.to("#gap", {{attr: {{x1: 505, y1: 530}}, duration: {E(31.26) - E(27.4):.2f}, ease: "power2.inOut"}}, {E(27.4):.2f});')
T(f'tl.to("#lblKita", {{x: 340, y: -150, duration: {E(31.26) - E(27.4):.2f}, ease: "power2.inOut"}}, {E(27.4):.2f});')
# "ujian hidup kita": exam -> ujian hidup
T(f'tl.to("#strike", {{strokeDashoffset: 0, duration: 0.3}}, {E(33.58):.2f});')
T(f'tl.fromTo("#lblHidup", {{opacity: 0, clipPath: "inset(0% 100% 0% 0%)"}}, {{opacity: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "none"}}, {E(33.9):.2f});')
T(f'tl.to(["#lblSoal", "#tagLine"], {{opacity: 0, duration: 0.3}}, {E(33.58):.2f});')
T(f'tl.fromTo("#lblAllah", {{opacity: 0, clipPath: "inset(0% 100% 0% 0%)"}}, {{opacity: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 0.8, ease: "none"}}, {E(39.06):.2f});')
T(f'tl.to("#under", {{strokeDashoffset: 0, duration: 0.4}}, {E(40.36):.2f});')
T(f'tl.to(["#exam", "#skema", "#dot", "#gap", "#lblKita", "#lblHidup", "#lblAllah", "#strike", "#under"], {{opacity: 0, y: -30, duration: 0.35, ease: "power2.in"}}, {E(41.10):.2f});')
# point 2
fill(1, E(41.50), 1.0)
T(f'tl.fromTo("#note", {{y: -50, opacity: 0, rotation: -12}}, {{y: 0, opacity: 1, rotation: -4, duration: 0.45, ease: "back.out(1.5)"}}, {E(43.2):.2f});')
T(f'tl.fromTo("#note .w", {{clipPath: "inset(0% 100% 0% 0%)"}}, {{clipPath: "inset(0% 0% 0% 0%)", duration: 1.6, ease: "none"}}, {E(43.42):.2f});')
# "kita sebar umumkan, kita beritahu orang lain": copies of the note scatter outward
T(f'tl.fromTo("#copies .cp", {{opacity: 0, x: 0, y: 0, scale: 0.4}}, {{opacity: 1, x: (i) => [-480, -220, 80, 150][i], y: (i) => [330, 420, 430, 320][i], scale: 1, rotation: (i) => [-20, 8, -10, 18][i], duration: 0.9, stagger: 0.12, ease: "power2.out"}}, {E(48.04):.2f});')
T(f'tl.to("#copies .cp", {{opacity: 0, duration: 0.3}}, {E(50.4):.2f});')
# "ada dua kemungkinan": the line forks in two, on his two-finger gesture
T(f'tl.to("#forkA", {{strokeDashoffset: 0, duration: 0.35}}, {E(50.72):.2f});')
T(f'tl.to("#forkB", {{strokeDashoffset: 0, duration: 0.35}}, {E(50.95):.2f});')
T(f'tl.fromTo("#n1", {{opacity: 0, scale: 0.5}}, {{opacity: 1, scale: 1, duration: 0.25}}, {E(50.80):.2f});')
T(f'tl.fromTo("#n2", {{opacity: 0, scale: 0.5}}, {{opacity: 1, scale: 1, duration: 0.25}}, {E(51.05):.2f});')
T(f'tl.fromTo("#friend", {{y: 40, opacity: 0, rotation: -14}}, {{y: 0, opacity: 1, rotation: -5, duration: 0.45, ease: "back.out(1.5)"}}, {E(52.34):.2f});')
T(f'tl.fromTo("#friend .sub", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {E(53.56):.2f});')
T(f'tl.fromTo("#enemy", {{y: 40, opacity: 0, rotation: 14}}, {{y: 0, opacity: 1, rotation: 4, duration: 0.45, ease: "back.out(1.5)"}}, {E(55.24):.2f});')
# point 3: fork clears; note folds and goes to ONE trusted person
T(f'tl.to(["#friend", "#enemy", "#forkA", "#forkB", "#n1", "#n2"], {{opacity: 0, duration: 0.35}}, {E(56.70):.2f});')
fill(2, E(57.00), 1.6)
T(f'tl.fromTo("#trust", {{y: 40, opacity: 0, rotation: 10}}, {{y: 0, opacity: 1, rotation: 3, duration: 0.45, ease: "back.out(1.5)"}}, {E(59.46):.2f});')
T(f'tl.to("#note", {{scaleX: 0.32, scaleY: 0.42, rotation: 8, duration: 0.45, ease: "power2.inOut"}}, {E(60.3):.2f});')
T(f'tl.to("#note", {{x: -70, y: 225, duration: 0.6, ease: "power2.inOut"}}, {E(60.80):.2f});')
T(f'tl.to("#jag", {{strokeDashoffset: 0, duration: 0.45}}, {E(62.40):.2f});')
T(f'tl.fromTo("#lblCalm", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {E(62.78):.2f});')
T(f'tl.to("#jag", {{opacity: 0, duration: 0.5}}, {E(63.38):.2f});')
T(f'tl.to("#calm", {{strokeDashoffset: 0, duration: 0.7, ease: "sine.inOut"}}, {E(63.38):.2f});')
T(f'tl.to(["#trust", "#note", "#oneLine", "#calm", "#lblCalm"], {{opacity: 0, duration: 0.35}}, {E(67.10):.2f});')
# recap: "ingat tiga nasihat ni"
T(f'tl.to("#list", {{x: 260, y: 40, scale: 1.18, rotation: 0, duration: 0.7, ease: "power3.inOut"}}, {E(67.40):.2f});')
for i, t in enumerate([68.46, 68.82, 69.38]):
    T(f'tl.fromTo("#list .r{i}", {{scale: 1}}, {{scale: 1.07, duration: 0.18, yoyo: true, repeat: 1, transformOrigin: "0% 50%"}}, {E(t):.2f});')
T(f'tl.to("#list", {{y: -900, rotation: -6, duration: 0.6, ease: "power2.in"}}, {E(72.12):.2f});')

css_rows = "\n".join(f"      .r{i} {{ top: {150 + i*92}px; }}" for i in range(3))
page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Special+Elite&family=Montserrat:wght@800;900&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; color: #2b2622; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 42%; filter: sepia(0.07) saturate(1.04); }}
      #vig {{ position: absolute; inset: 0; z-index: 2; pointer-events: none;
              background: radial-gradient(ellipse 80% 70% at 50% 48%, rgba(0,0,0,0) 60%, rgba(40,20,0,0.32) 100%); }}
      .pp {{ position: absolute; z-index: 4; filter: drop-shadow(0 10px 14px rgba(0,0,0,0.38)); }}
      .sheet {{ position: absolute; inset: 0; background-color: #f2e6cb;
               background-image: radial-gradient(circle at 18% 22%, rgba(160,120,60,0.10), transparent 40%),
                                 radial-gradient(circle at 82% 78%, rgba(150,110,50,0.12), transparent 45%),
                                 repeating-linear-gradient(97deg, rgba(120,90,40,0.035) 0 2px, transparent 2px 7px); }}
      .tape {{ position: absolute; width: 130px; height: 40px; background: rgba(238,226,178,0.82); z-index: 2;
               box-shadow: 0 1px 3px rgba(0,0,0,0.18);
               clip-path: polygon(0 8%,6% 0,12% 10%,18% 0,24% 8%,100% 0,94% 12%,100% 25%,95% 40%,100% 55%,94% 70%,100% 85%,95% 100%,0 100%,5% 85%,0 70%,6% 55%,0 40%,5% 25%); }}
      .tw {{ font-family: "Special Elite", monospace; color: #2b2622; letter-spacing: 1px; }}
      .hand {{ font-family: "Caveat", cursive; font-weight: 700; color: #2b2622; }}
      .red {{ color: #b23a2e; }} .blue {{ color: #3b6ea5; }} .ink2 {{ color: #6b5d4f; }}
      .rule {{ position: absolute; left: 24px; right: 24px; height: 2px; background: rgba(59,110,165,0.28); }}
      .stamp {{ position: absolute; font-family: "Special Elite", monospace; color: #b23a2e; border: 4px solid #b23a2e; padding: 2px 10px; font-size: 30px; opacity: 0; border-radius: 6px; }}
      .s1 {{ left: 70px; top: 262px; transform: rotate(-12deg); }}
      .s2 {{ left: 92px; top: 318px; transform: rotate(7deg); font-size: 26px; }}
      .row {{ position: absolute; left: 28px; right: 20px; height: 84px; opacity: 0.45; }}
{css_rows}
      .row .box {{ position: absolute; left: 0; top: 14px; width: 40px; height: 40px; border: 3px solid #2b2622; border-radius: 4px; }}
      .row .num {{ position: absolute; left: 52px; top: 2px; font-family: "Caveat"; font-weight: 700; font-size: 46px; }}
      .row .rt {{ position: absolute; left: 92px; right: 14px; top: 6px; font-size: 40px; line-height: 0.95; }}
      .row .w {{ display: inline-block; padding-right: 10px; clip-path: inset(0% 100% 0% 0%); }}
      .row .tick {{ position: absolute; left: -2px; top: 0px; width: 54px; height: 54px; overflow: visible; }}
      .tick path {{ fill: none; stroke: #b23a2e; stroke-width: 7; stroke-linecap: round; }}
      .r2 .rt {{ font-size: 33px; }}
      #note .w {{ display: inline-block; }}
      .pp.top {{ z-index: 6; }}
      .face {{ display: block; width: 150px; height: 165px; margin: 22px auto 0; }}
      #ink {{ position: absolute; left: 0; top: 0; z-index: 5; overflow: visible; }}
      .lbl {{ position: absolute; z-index: 6; opacity: 0; text-shadow: 0 0 10px rgba(255,248,230,0.95), 0 0 3px rgba(255,248,230,1); }}
      #lblSoal {{ left: 600px; top: 610px; font-size: 44px; line-height: 0.95; transform: rotate(-4deg); }}
      #lblKita {{ left: 120px; top: 720px; font-size: 54px; }}
      #lblHidup {{ left: 790px; top: 92px; font-size: 54px; transform: rotate(4deg); z-index: 7; }}
      #lblAllah {{ left: 540px; top: 640px; font-size: 44px; line-height: 1.0; }}
      #lblCalm {{ left: 700px; top: 760px; font-size: 46px; }}
      .big {{ font-size: 64px; }}
      #n1 {{ left: 660px; top: 360px; }} #n2 {{ left: 900px; top: 360px; }}
      #copies .cp {{ position: absolute; width: 110px; height: 60px; opacity: 0; z-index: 4; background: #f2e6cb;
                     box-shadow: 0 6px 10px rgba(0,0,0,0.35);
                     background-image: repeating-linear-gradient(0deg, transparent 0 12px, rgba(43,38,34,0.55) 12px 15px, transparent 15px 22px); background-size: 80% 100%; background-repeat: no-repeat; background-position: center; }}
      #copies {{ position: absolute; inset: 0; z-index: 4; }}
      .cap {{ position: absolute; left: 70px; right: 150px; top: 1215px; height: 200px; display: flex; align-items: center; justify-content: center; z-index: 8; }}
      .cap-in {{ text-align: center; font-weight: 900; font-size: 70px; line-height: 1.1; color: #fff; letter-spacing: 0.5px;
                 -webkit-text-stroke: 10px #1d1813; paint-order: stroke fill; text-shadow: 0 6px 18px rgba(0,0,0,0.5); }}
      .cap .hl {{ color: #ffd75e; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(f'      <video id="v{k}" class="clip seg" src="{VIDEO}" playsinline data-start="{e(a):.2f}" data-duration="{b-a:.2f}" data-media-start="{a:.2f}" data-track-index="0" data-has-audio="true" data-layout-allow-overflow style="transform: scale({sc});"></video>' for k,(a,b,sc) in enumerate(SEGS))}
      <div id="vig" class="clip" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="2"></div>
      <div id="gfx" class="clip" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="3" data-layout-allow-overflow data-layout-allow-on-face style="position:absolute;inset:0;z-index:4;transform:translateY(40px)">
        {loc}
        {checklist}
        {skema}
        {exam}
        {note}
        {friend}
        {enemy}
        {trust}
        {svg}
        {labels}
      </div>
{chr(10).join(cap_html)}
      <audio id="music" src="assets/music.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="5" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      document.querySelectorAll(".draw").forEach(p => {{ const L = p.getTotalLength() + 2; p.style.strokeDasharray = L; p.style.strokeDashoffset = L; }});
      gsap.set(["#exam", "#skema", "#note", "#friend", "#enemy", "#trust", "#dot", "#gap", "#loc"], {{opacity: 0}});
      gsap.set("#list", {{x: -520}});
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_anim)}
{chr(10).join(A)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page)
print("total", TOTAL, "captions", len(cards))
for c in cards: print(f'{e(c[0]["s"]):6.2f}  ' + " ".join(x["t"] for x in c))
