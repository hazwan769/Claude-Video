# Generates index.html for "Syukur 4 Perkara" (Scrapbook Documentary).
# All times here are EDIT times (after the approved trims). src = source-file time.
import sys, html, random
import os
OUT = sys.argv[1] if len(sys.argv) > 1 else "index.html"
HERE = os.path.dirname(os.path.abspath(OUT))
VIDEO_SRC = "footage_voiceclean.mp4" if os.path.exists(os.path.join(HERE, "footage_voiceclean.mp4")) else "footage_copy.mp4"

# footage segments: (id, edit_start, src_start, src_end)
# v2 fix: the "pauses" at src 52.32-53.16 and 74.56-75.25 were spoken selawat (Whisper only wrote "SAW"),
# and the selawat after the last "SAW" runs to src ~90.35. No internal cuts now; the tail ends at src 90.60.
SEGS = [("v0", 0.00, 0.95, 90.60)]
VID_END = 89.65          # last footage frame
# caption/label times below were written against the v1 cut list; map them to the uncut timeline
def remap(t):
    return t if t < 51.55 else (t + 0.45 if t < 73.30 else t + 1.35)
PUNCH_IN = remap(73.30)  # src 75.60
END_HOLD = 1.50          # freeze-frame end card
TOTAL = VID_END + END_HOLD

def src_of(t):
    for _, es, a, b in SEGS:
        if es <= t < es + (b - a):
            return a + t - es
    return SEGS[-1][3]

# ---------- captions: (start, text); [x] = marker highlight. Faithful to speech, spelling fixed.
CAPS = [
 (0.10, "Hai, assalamualaikum"),
 (1.35, "Ini saya nak kongsikan"),
 (3.20, "tentang syukur"),
 (4.83, "[Empat perkara]"),
 (6.15, "empat perkara utama"),
 (7.51, "yang kita kena bersyukur"),
 (9.20, "dalam hidup kita"),
 (9.91, "Yang pertama"),
 (10.57, "adalah kita bersyukur"),
 (11.79, "bahawa [Allah cipta kita]"),
 (13.40, "Sebab Allah ada hak"),
 (14.59, "tak cipta kita"),
 (16.05, "Jadi bersyukurlah"),
 (17.39, "Allah cipta kita"),
 (18.13, "Yang keduanya ialah"),
 (19.05, "Allah cipta kita"),
 (19.95, "kena bersyukur"),
 (21.29, "Allah cipta kita"),
 (22.31, "sebagai [manusia]"),
 (23.60, "Sebab Allah ada hak"),
 (24.89, "untuk cipta kita"),
 (25.55, "sebagai makhluk yang lain"),
 (26.61, "Binatang, kayu-kayan,"),
 (28.35, "batu, laut, gunung"),
 (29.97, "semua kan"),
 (30.37, "Jadi alhamdulillah"),
 (32.50, "Dan yang ketiganya ialah"),
 (34.21, "bersyukur kerana"),
 (35.75, "Allah cipta kita"),
 (36.55, "sebagai manusia"),
 (37.99, "yang [beriman]"),
 (38.53, "Lahir-lahir"),
 (39.05, "orang yang beriman"),
 (39.77, "Alhamdulillah"),
 (40.70, "Dan tuan-tuan, puan-puan"),
 (42.30, "Yang seterusnya ialah"),
 (43.77, "bersyukur"),
 (44.97, "Allah cipta kita"),
 (46.35, "sebagai orang yang beriman"),
 (48.30, "di dalam kalangan"),
 (49.51, "[umat Nabi Muhammad SAW]"),
 (51.76, "Okey, saya ulang sekali lagi"),
 (53.60, "Bersyukurlah yang pertama"),
 (55.20, "Bersyukurlah"),
 (56.04, "kerana Allah cipta kita"),
 (57.12, "sebagai manusia yang beriman"),
 (60.60, "dalam kalangan"),
 (61.38, "umat Nabi Muhammad SAW"),
 (63.80, "Jadi tuan-tuan, puan-puan"),
 (64.96, "Alhamdulillah"),
 (66.10, "Sekarang saya berada"),
 (67.24, "di [Masjid Nabawi]"),
 (69.12, "Jadi inilah"),
 (70.54, "kota cinta"),
 (71.24, "kota Nabi Muhammad SAW"),
 (73.44, "Kota yang penuh"),
 (74.52, "kasih sayang Nabi"),
 (76.60, "Kita akan terasa"),
 (77.80, "tenang sahaja"),
 (79.06, "berada di sini"),
 (79.74, "Jadi semoga"),
 (80.62, "yang lihat video ini"),
 (82.00, "dapat menjejaki"),
 (83.24, "kota Madinah Al-Munawwarah"),
 (85.14, "Kota cinta Nabi Muhammad SAW"),
]
CAPS = [(remap(t), x) for t, x in CAPS]
CAP_END = VID_END

# ---------- scrapbook stack: nested cards (rel. to stack box)
SX, SY, SW, SH = 110, 1290, 790, 300
CARDS = [  # (x, y, w, h, paper, rot, label, label_centered)
 (0,   0,   790, 300, "#EFE3CB", -0.6, "1 · Dicipta", False),
 (28,  58,  734, 232, "#E4D0AB",  0.4, "2 · Sebagai manusia", False),
 (56,  116, 678, 164, "#F5EDDC", -0.3, "3 · Beriman", False),
 (84,  174, 622, 96,  "#E9C46A",  0.5, "4 · Umat Nabi Muhammad SAW", True),
]
CARD_IN = [12.21, 22.59, 38.17, 49.51]          # "Allah cipta kita" / "manusia" / "beriman" / "umat"
OUTLINE_FOCUS = [9.91, 18.13, 32.95, 42.73]     # "Yang pertama/keduanya/ketiganya/seterusnya"
STACK_IN, STACK_OUT = 4.83, 51.80   # leaves after the selawat (src 52.75), before "Okey" (src 53.16)
TAGS = [  # alternatives named in speech, inside card-2 body: (word, t, x, y, rot)
 ("binatang", 26.61, 70, 128, -6), ("kayu-kayan", 27.65, 300, 198, 4), ("batu", 28.35, 520, 126, -3),
 ("laut", 28.75, 600, 206, 6), ("gunung", 29.07, 120, 214, 3)]
TAGS_OUT = 30.37
LOC_IN, LOC_OUT = remap(67.90), remap(72.80)

def torn(w, h, seed, amp=5.0, step=16):
    r = random.Random(seed); pts = []
    def j(): return r.uniform(-amp, amp)
    x = 0
    while x < w: pts.append((x, max(0, amp + j()))); x += step * r.uniform(0.6, 1.3)
    y = 0
    while y < h: pts.append((w - max(0, amp + j()), y)); y += step * r.uniform(0.6, 1.3)
    x = w
    while x > 0: pts.append((x, h - max(0, amp + j()))); x -= step * r.uniform(0.6, 1.3)
    y = h
    while y > 0: pts.append((max(0, amp + j()), y)); y -= step * r.uniform(0.6, 1.3)
    return "polygon(" + ",".join(f"{a:.1f}px {b:.1f}px" for a, b in pts) + ")"

def mark(t):
    out = []; i = 0
    while i < len(t):
        if t[i] == "[":
            k = t.index("]", i); out.append(f'<span class="hl">{html.escape(t[i+1:k])}</span>'); i = k + 1
        else:
            k = t.find("[", i); k = len(t) if k < 0 else k
            out.append(html.escape(t[i:k])); i = k
    return "".join(out)

def tape(cls, x, y, w, rot):
    return f'<div class="tape {cls}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"></div>'

A = []   # gsap lines
def g(s): A.append("      " + s)

# ---- footage
vids = []
for vid, es, a, b in SEGS:
    vids.append(f'      <video id="{vid}" class="clip seg" src="{VIDEO_SRC}" playsinline data-has-audio="true" data-start="{es:.2f}" data-duration="{b-a:.2f}" data-media-start="{a:.2f}" data-track-index="0" data-layout-allow-overflow></video>')
g('tl.fromTo("#v0", {scale: 1}, {scale: 1.06, duration: %.2f, ease: "none"}, %.2f);' % (VID_END - PUNCH_IN, PUNCH_IN))

# ---- captions
caps = []
for k, (s, txt) in enumerate(CAPS):
    e = CAPS[k + 1][0] if k + 1 < len(CAPS) else CAP_END
    rot = (-1.4, 1.1, -0.6, 1.5)[k % 4]
    caps.append(f'      <div id="c{k}" class="clip cap" data-start="{s:.2f}" data-duration="{e-s:.2f}" data-track-index="1" data-layout-allow-on-face>'
                f'<div class="strip" style="transform:rotate({rot}deg)"><span>{mark(txt)}</span></div></div>')
    g(f'tl.fromTo("#c{k} .strip", {{y: 10, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.14, ease: "power2.out"}}, {s:.2f});')

# ---- stack
st = []
for i, (x, y, w, h, paper, rot, label, centered) in enumerate(CARDS):
    st.append(f'        <div id="ol{i}" class="outline" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{9+2*i}"><span class="num">{i+1}</span></div>')
    lab = f'<div class="lab {"center" if centered else ""}">{html.escape(label)}</div>'
    st.append(f'        <div id="cd{i}" class="cardw" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{10+2*i};transform:rotate({rot}deg)">'
              f'<div class="card" style="width:{w}px;height:{h}px;background-color:{paper};clip-path:{torn(w,h,i+3)}">{lab}</div>'
              + (tape("t1", -24, h-52, 90, 52) if i == 0 else '') + f'{tape("t2", w-118, -12, 100, 6)}</div>')
# empty slot + photo cutout (point 1): shown inside card-1 body before card 2 arrives
st.append(f'        <div id="slot" style="left:{SW/2-78:.0f}px;top:64px;width:156px;height:214px"></div>')
st.append(f'        <div id="photo" style="left:{SW/2-78:.0f}px;top:64px;width:156px;height:214px">'
          f'<img src="assets/photo_cutout.jpg" style="clip-path:{torn(156,214,42,3.5,12)}"/>{tape("pt", 38, -12, 80, -4)}</div>')
for n, (word, t, x, y, r) in enumerate(TAGS):
    st.append(f'        <div id="tg{n}" class="tag" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><i></i>{html.escape(word)}</div>')
st.append('''        <svg id="ann" viewBox="0 0 790 300" width="790" height="300"><path id="annp" d="M 470 236 C 420 250, 330 236, 300 168" fill="none" stroke="#7A3B1E" stroke-width="4" stroke-linecap="round"/><path id="annh" d="M 286 186 L 300 166 L 318 182" fill="none" stroke="#7A3B1E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div id="anntext">sejak lahir</div>''')

g(f'tl.fromTo("#stack", {{opacity: 0}}, {{opacity: 1, duration: 0.2}}, {STACK_IN:.2f});')
for i in range(4):
    g(f'tl.fromTo("#ol{i}", {{opacity: 0, scale: 0.92}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)"}}, {STACK_IN + 0.16*i:.2f});')
g(f'tl.to("#stack .outline", {{opacity: 0.4, duration: 0.4}}, {STACK_IN + 2.2:.2f});')
for i, t in enumerate(OUTLINE_FOCUS):
    g(f'tl.to("#ol{i}", {{opacity: 1, duration: 0.25}}, {t:.2f});')
    g(f'tl.fromTo("#ol{i}", {{scale: 1}}, {{scale: 1.025, duration: 0.22, yoyo: true, repeat: 1, ease: "power1.inOut"}}, {t:.2f});')
for i, t in enumerate(CARD_IN):
    rot = CARDS[i][5]
    g(f'tl.fromTo("#cd{i}", {{y: -46, rotation: {rot-6}, opacity: 0, scale: 1.05}}, {{y: 0, rotation: {rot}, opacity: 1, scale: 1, duration: 0.45, ease: "power3.out"}}, {t:.2f});')
    g(f'tl.fromTo("#cd{i} .tape", {{scaleX: 0, opacity: 0}}, {{scaleX: 1, opacity: 1, duration: 0.18, stagger: 0.08}}, {t+0.35:.2f});')
# point 1: photo taped in -> "tak cipta" lifts it away (empty slot) -> re-taped -> moves to corner
g(f'tl.fromTo("#slot", {{opacity: 0}}, {{opacity: 1, duration: 0.2}}, {CARD_IN[0]+0.2:.2f});')
g(f'tl.fromTo("#photo", {{opacity: 0, y: -30, rotation: -9}}, {{opacity: 1, y: 0, rotation: -2, duration: 0.4, ease: "power3.out"}}, {CARD_IN[0]+0.45:.2f});')
g('tl.to("#photo", {opacity: 0.0, y: -40, rotation: -12, duration: 0.5, ease: "power2.in"}, 14.59);')
g('tl.to("#photo", {opacity: 1, y: 0, rotation: -2, duration: 0.45, ease: "back.out(1.6)"}, 17.39);')
g(f'tl.to("#slot", {{opacity: 0, duration: 0.2}}, 18.13);')
g(f'tl.to("#photo", {{x: {SW-138-(SW/2-78):.0f}, y: -82, scale: 0.52, rotation: 7, duration: 0.55, ease: "power3.inOut"}}, 18.13);')
# point 2: the alternatives named in speech, then swept aside
for n, (word, t, x, y, r) in enumerate(TAGS):
    g(f'tl.fromTo("#tg{n}", {{opacity: 0, scale: 0.6}}, {{opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.4)"}}, {t:.2f});')
    dx = -260 if x < 350 else 260
    g(f'tl.to("#tg{n}", {{x: {dx}, opacity: 0, duration: 0.45, ease: "power2.in"}}, {TAGS_OUT + 0.07*n:.2f});')
# point 3: "lahir-lahir orang yang beriman" -> annotation inside card-3 body
g('tl.fromTo("#annp", {strokeDasharray: 260, strokeDashoffset: 260}, {strokeDashoffset: 0, duration: 0.45, ease: "power2.out"}, 38.53);')
g('tl.fromTo("#annh", {opacity: 0}, {opacity: 1, duration: 0.1}, 38.95);')
g('tl.fromTo("#anntext", {opacity: 0, x: -8}, {opacity: 1, x: 0, duration: 0.3}, 38.70);')
g('tl.to(["#ann", "#anntext"], {opacity: 0, duration: 0.3}, 41.50);')
# point 4 landed: the whole stack settles, then leaves before the repeat
g('tl.fromTo("#stackin", {scale: 1}, {scale: 1.035, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut"}, 50.40);')
g(f'tl.to("#stackin", {{y: 380, rotation: 4, opacity: 0, duration: 0.45, ease: "power2.in"}}, {STACK_OUT:.2f});')

# ---- location label (quotes "Masjid Nabawi"; arrow to the real architecture behind him)
g(f'tl.fromTo("#loc", {{opacity: 0, y: -24, rotation: 9}}, {{opacity: 1, y: 0, rotation: 4, duration: 0.4, ease: "power3.out"}}, {LOC_IN:.2f});')
g(f'tl.fromTo("#locarrow path", {{strokeDasharray: 600, strokeDashoffset: 600}}, {{strokeDashoffset: 0, duration: 0.6, ease: "power2.inOut"}}, {LOC_IN+0.35:.2f});')
g(f'tl.to(["#loc", "#locarrow"], {{opacity: 0, duration: 0.3}}, {LOC_OUT-0.3:.2f});')

# ---- end card: freeze frame becomes a taped photo on paper
g(f'tl.fromTo("#endbg", {{opacity: 0}}, {{opacity: 1, duration: 0.35}}, {VID_END:.2f});')
g(f'tl.fromTo("#polar", {{scale: 1.0, rotation: 0, y: 0}}, {{scale: 0.64, rotation: -3, y: -150, duration: 0.6, ease: "power3.inOut"}}, {VID_END:.2f});')
g(f'tl.fromTo("#polar .frame", {{padding: 0}}, {{padding: "34px 34px 190px 34px", duration: 0.6, ease: "power3.inOut"}}, {VID_END:.2f});')
g(f'tl.fromTo("#polar .tape", {{opacity: 0}}, {{opacity: 1, duration: 0.15}}, {VID_END+0.55:.2f});')
g(f'tl.fromTo("#endhand", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {VID_END+0.5:.2f});')
g(f'tl.fromTo("#endsub", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.3}}, {VID_END+0.7:.2f});')

MUSIC = (f'      <audio id="music" src="assets/music_calm.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="6" data-volume="1"></audio>'
         if os.path.exists(os.path.join(HERE, "assets/music_calm.wav")) else "")
NOISE = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.15  0 0 0 0.16 0'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)'/></svg>")

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bitter:wght@700;800&family=Caveat:wght@600;700&family=Special+Elite&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 32%; filter: sepia(0.07) saturate(1.04); }}
      .paper {{ background-image: url("{NOISE}"); }}
      /* captions: torn paper label strip */
      .cap {{ position: absolute; left: 40px; right: 40px; top: 1150px; height: 110px; display: flex; align-items: center; justify-content: center; z-index: 30; }}
      .strip {{ filter: drop-shadow(0 6px 10px rgba(0,0,0,0.35)); }}
      .strip > span {{ display: block; white-space: nowrap; padding: 14px 30px 16px; font-family: "Bitter", serif; font-weight: 800; font-size: 54px; color: #2B2118;
                     background: #F6EEDD url("{NOISE}"); clip-path: polygon(0 6%,3% 0,9% 5%,16% 1%,24% 6%,33% 0,41% 4%,50% 1%,58% 6%,67% 1%,75% 5%,83% 0,91% 5%,97% 1%,100% 7%,99% 50%,100% 94%,96% 100%,89% 95%,81% 100%,73% 94%,64% 99%,56% 95%,47% 100%,39% 94%,30% 99%,22% 95%,13% 100%,6% 95%,0 99%,1% 50%); }}
      .hl {{ background: linear-gradient(transparent 56%, rgba(226,160,52,0.8) 56%, rgba(226,160,52,0.8) 90%, transparent 90%); }}
      /* stack */
      #stack {{ position: absolute; left: {SX}px; top: {SY}px; width: {SW}px; height: {SH}px; z-index: 20; }}
      #stackin {{ position: absolute; inset: 0; transform-origin: 50% 60%; }}
      .outline {{ position: absolute; border: 4px dashed #F4ECDC; border-radius: 6px; filter: drop-shadow(0 0 2px rgba(0,0,0,0.7)); opacity: 0; }}
      .num {{ position: absolute; left: 12px; top: 8px; width: 40px; height: 40px; border-radius: 50%; background: #F4ECDC; color: #2B2118;
              font-family: "Special Elite", monospace; font-size: 28px; line-height: 40px; text-align: center; }}
      .cardw {{ position: absolute; filter: drop-shadow(0 8px 12px rgba(0,0,0,0.4)); opacity: 0; }}
      .card {{ position: absolute; inset: 0; background-image: url("{NOISE}"); }}
      .lab {{ position: absolute; left: 22px; top: 4px; font-family: "Caveat", cursive; font-weight: 700; font-size: 40px; color: #3A2A1C; white-space: nowrap; }}
      .lab.center {{ left: 0; right: 0; top: 18px; text-align: center; font-size: 48px; }}
      .tape {{ position: absolute; height: 34px; background: rgba(250,243,222,0.82); box-shadow: 0 1px 2px rgba(0,0,0,0.15); transform-origin: 50% 50%;
               background-image: repeating-linear-gradient(90deg, rgba(0,0,0,0.035) 0 2px, transparent 2px 7px);
               clip-path: polygon(0 10%,4% 0,8% 12%,12% 0,100% 0,96% 14%,100% 30%,96% 48%,100% 66%,96% 84%,100% 100%,8% 100%,4% 88%,0 100%,4% 70%,0 50%,4% 30%); }}
      #slot {{ position: absolute; z-index: 18; border: 4px dashed #8C6A4A; border-radius: 4px; opacity: 0; }}
      #photo {{ position: absolute; z-index: 19; opacity: 0; filter: drop-shadow(0 6px 8px rgba(0,0,0,0.45)); transform-origin: 50% 50%; }}
      #photo img {{ width: 100%; height: 100%; object-fit: cover; display: block; border: 0; }}
      .tag {{ position: absolute; z-index: 17; opacity: 0; padding: 6px 18px 6px 34px; background: #D9B98A url("{NOISE}"); color: #2B2118; border-radius: 4px 14px 14px 4px;
              font-family: "Special Elite", monospace; font-size: 32px; white-space: nowrap; box-shadow: 0 4px 8px rgba(0,0,0,0.35); }}
      .tag i {{ position: absolute; left: 12px; top: 50%; width: 12px; height: 12px; margin-top: -6px; border-radius: 50%; background: #7A5A3A; }}
      #ann {{ position: absolute; left: 0; top: 0; z-index: 16; overflow: visible; }}
      #anntext {{ position: absolute; left: 480px; top: 200px; z-index: 16; font-family: "Caveat", cursive; font-weight: 700; font-size: 50px; color: #7A3B1E; opacity: 0; white-space: nowrap; }}
      /* location label */
      #loc {{ position: absolute; left: 850px; top: 190px; width: 210px; z-index: 25; opacity: 0; filter: drop-shadow(0 6px 10px rgba(0,0,0,0.35)); }}
      #loc .card2 {{ position: relative; padding: 22px 14px 16px; background: #F6EEDD url("{NOISE}"); text-align: center; clip-path: {torn(210,190,77,4,14)}; height: 190px; }}
      #loc .big {{ font-family: "Caveat", cursive; font-weight: 700; font-size: 58px; line-height: 0.95; color: #2B2118; }}
      #loc .small {{ margin-top: 10px; font-family: "Special Elite", monospace; font-size: 26px; color: #6B4A2E; }}
      #locarrow {{ position: absolute; left: 0; top: 0; z-index: 24; overflow: visible; }}
      /* end card */
      #endbg {{ position: absolute; inset: 0; z-index: 40; opacity: 0; background-color: #EADBC0; }}
      #polar {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 41; transform-origin: 50% 50%; }}
      #polar .frame {{ position: absolute; inset: 0; background: #FBF7EE; box-shadow: 0 18px 40px rgba(0,0,0,0.35); }}
      #polar .frame img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
      #polar .tape {{ height: 70px; opacity: 0; }}
      #endhand {{ position: absolute; left: 0; right: 0; top: 1318px; z-index: 42; opacity: 0; text-align: center; font-family: "Caveat", cursive; font-weight: 700; font-size: 64px; color: #2B2118; transform: rotate(-3deg); }}
      #endsub {{ position: absolute; left: 0; right: 0; top: 1500px; z-index: 42; opacity: 0; text-align: center; font-family: "Special Elite", monospace; font-size: 38px; color: #5A3E27; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
{chr(10).join(caps)}
      <div id="stack" class="clip" data-start="{STACK_IN:.2f}" data-duration="{STACK_OUT+0.5-STACK_IN:.2f}" data-track-index="2">
       <div id="stackin">
{chr(10).join(st)}
       </div>
      </div>
      <div id="locwrap" class="clip" data-start="{LOC_IN:.2f}" data-duration="{LOC_OUT-LOC_IN:.2f}" data-track-index="3" style="position:absolute;inset:0;z-index:25">
        <svg id="locarrow" viewBox="0 0 1080 1920" width="1080" height="1920"><path d="M 868 236 C 760 96, 560 92, 440 178" fill="none" stroke="#F6EEDD" stroke-width="6" stroke-linecap="round" style="filter: drop-shadow(0 0 3px rgba(0,0,0,0.6))"/><path d="M 470 150 L 438 180 L 478 192" fill="none" stroke="#F6EEDD" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" style="filter: drop-shadow(0 0 3px rgba(0,0,0,0.6))"/></svg>
        <div id="loc">{tape("lt", 60, -16, 96, -5)}<div class="card2"><div class="big">Masjid<br/>Nabawi</div><div class="small">Madinah</div></div></div>
      </div>
      <div id="endwrap" class="clip" data-start="{VID_END:.2f}" data-duration="{END_HOLD:.2f}" data-track-index="4" style="position:absolute;inset:0;z-index:40">
        <div id="endbg" class="paper"></div>
        <div id="polar"><div class="frame"><img src="assets/end_freeze.jpg"/></div>{tape("e1", 60, -10, 260, -12)}{tape("e2", 760, -10, 260, 10)}</div>
        <div id="endhand">Madinah Al-Munawwarah</div>
        <div id="endsub">Kota cinta Nabi Muhammad SAW</div>
      </div>
{MUSIC}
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
print(f"captions: {len(CAPS)}  total: {TOTAL:.2f}s")
