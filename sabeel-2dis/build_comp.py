# Generates index.html for "Sabeel 2 Disember + Wakaf": HyperFrames composition, 1080x1920, all times in EDIT seconds.
# Style: Cutout Type Collage (cut-paper letter blocks for headlines, tidy solid paper strips for supporting copy).
import sys, html, random
OUT = sys.argv[1]
random.seed(1207)

# (id, file, edit_start, src_start, duration)
CLIPS = [
    ("sabeel", "assets/sabeel.mp4",     0.000,  0.000, 20.667),  # edited Sabeel video, old song removed (muted)
    ("agihA",  "assets/agih.mp4",      20.667, 76.000,  5.000),  # wide: crowd in front of the masjid arches
    ("agihB",  "assets/agih.mp4",      25.667, 57.000,  8.000),  # team opens boxes, hands out packs
    ("agihC",  "assets/agih.mp4",      33.667, 87.500,  4.000),  # orange-vest team handing to jemaah
    ("talk",   "assets/waqaf_talk.mp4",37.667,  0.000, 34.300),  # Ustaz: thanks for the waqf (voice in mix.wav)
    ("kursi",  "assets/kursi84.mp4",   71.967,  0.000, 11.870),  # chairs at gate 84
    ("quran",  "assets/quran_rak.mp4", 83.837,  0.000, 10.500),  # Quran placed on the shelf
    ("tk",     "assets/sabeel.mp4",    94.337, 20.667,  1.466),  # Sabeel's own "Terima Kasih" end card, moved to the end
]
TOTAL = 95.803
TS = 37.667  # talk start; caption times below are TALK SOURCE seconds (+TS)

# captions: (src_time, [lines]); [x] = highlighted chip
CAPS = [
 (0.00, ["ASSALAMUALAIKUM", "WARAHMATULLAHI WABARAKATUH"]),
 (1.90, ["TERIMA KASIH KEPADA", "TUAN-TUAN, PUAN-PUAN"]),
 (3.68, ["MAK AYAH, ABANG AKAK", "SEMUA PARA JEMAAH"]),
 (5.50, ["DAN AHLI KELUARGA", "YANG BERADA DI [MALAYSIA]"]),
 (7.84, ["[ALHAMDULILLAH]", "TERIMA KASIH KERANA"]),
 (9.30, ["TURUT MENYUMBANGKAN", "[WAKAF AL-QURAN]"]),
 (10.80,["UNTUK DIMASUKKAN KE DALAM", "[MASJIDIL HARAM]"]),
 (13.64,["KITA ADA", "GRUP [2 DISEMBER]"]),
 (16.06,["[16 BUAH] NASKHAH AL-QURAN"]),
 (18.50,["DAN INSYAALLAH", "[10 BUAH] KURSI"]),
 (20.68,["DAN SEMOGA SEPANJANG"]),
 (23.14,["ORANG GUNA, ORANG BACA"]),
 (24.64,["ORANG GUNA KURSI,", "ORANG BACA AL-QURAN"]),
 (26.68,["SEMOGA TUAN-TUAN, PUAN-PUAN", "YANG MENYUMBANG INI"]),
 (29.36,["MENDAPAT", "[PAHALA BERPANJANGAN]"]),
 (30.90,["HINGGA [AKHIRAT]"]),
 (31.70,["ASSALAMUALAIKUM", "WARAHMATULLAHI WABARAKATUH"]),
]
CAP_END = 34.30

PAPER = ["#F6EEDC", "#FFD21F", "#F47B20", "#1D2B53", "#FFFFFF", "#1E7F5C"]
INK   = {"#F6EEDC": "#1D2B53", "#FFD21F": "#1D2B53", "#F47B20": "#FFFFFF", "#1D2B53": "#FFFFFF", "#FFFFFF": "#1D2B53", "#1E7F5C": "#FFFFFF"}
FONTS = ["'Anton'", "'Archivo Black'", "'Abril Fatface'", "'Montserrat'"]

def cutout(word_id, text, size):
    """Cut-paper letters: each letter on its own slightly rotated paper block."""
    out = []; last = None
    for i, ch in enumerate(text):
        if ch == " ":
            out.append('<span class="sp"></span>'); continue
        c = random.choice([p for p in PAPER if p != last]); last = c
        f = random.choice(FONTS); r = random.uniform(-7, 7); dy = random.uniform(-6, 6)
        out.append(f'<span class="lt" style="background:{c};color:{INK[c]};font-family:{f};font-size:{size}px;'
                   f'--r:{r:.1f}deg;transform:translateY({dy:.0f}px) rotate({r:.1f}deg)">{html.escape(ch)}</span>')
    return f'<div class="cut" id="{word_id}">{"".join(out)}</div>'

def chip_text(t):
    out = []; i = 0
    while i < len(t):
        if t[i] == "[":
            j = t.index("]", i); out.append(f'<span class="chip">{html.escape(t[i+1:j])}</span>'); i = j + 1
        else:
            j = t.find("[", i); j = len(t) if j < 0 else j
            out.append(html.escape(t[i:j])); i = j
    return "".join(out)

els = []; anim = []
for k, (cid, f, es, ss, d) in enumerate(CLIPS):
    els.append(f'      <video id="{cid}" class="clip seg" src="{f}" muted playsinline data-start="{es:.3f}" data-duration="{d:.3f}" '
               f'data-media-start="{ss:.3f}" data-track-index="0" data-has-audio="false"></video>')

# --- supporting copy: captions on a tidy paper strip ---
for k, (s, lines) in enumerate(CAPS):
    e = CAPS[k + 1][0] if k + 1 < len(CAPS) else CAP_END
    inner = "".join(f'<div class="cl">{chip_text(l)}</div>' for l in lines)
    els.append(f'      <div id="cap{k}" class="clip cap" data-start="{TS+s:.3f}" data-duration="{e-s:.3f}" data-track-index="1"><div class="strip">{inner}</div></div>')
    anim.append(f'      tl.fromTo("#cap{k} .strip", {{y: 18, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.18, ease: "power2.out"}}, {TS+s:.3f});')

# --- headline 1: "16 NASKHAH AL-QURAN" as the number is said (src 16.06) ---
def headline(hid, start, dur, rows, top, size):
    body = "".join(cutout(f"{hid}r{i}", r, size) for i, r in enumerate(rows))
    els.append(f'      <div id="{hid}" class="clip hl" style="top:{top}px" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="2">{body}</div>')
    anim.append(f'      tl.from("#{hid} .lt", {{y: -60, rotation: "+=25", opacity: 0, duration: 0.28, ease: "back.out(2.4)", stagger: 0.035}}, {start:.3f});')
    anim.append(f'      tl.to("#{hid}", {{opacity: 0, y: -20, duration: 0.2}}, {start+dur-0.2:.3f});')

headline("h16", TS + 16.06, 2.40, ["16 NASKHAH", "AL-QURAN"], 820, 96)
headline("h10", TS + 18.94, 1.74, ["10 KURSI"], 860, 120)

# --- analogy: every use adds one paper link; then the ribbon runs past the frame edge = "berpanjangan" ---
USES = [(23.14, "GUNA"), (23.82, "BACA"), (24.64, "GUNA KURSI"), (25.72, "BACA AL-QURAN")]
links = []
for i, (s, w) in enumerate(USES):
    c = ["#FFD21F", "#F6EEDC", "#F47B20", "#FFFFFF"][i]
    links.append(f'<span class="link" id="u{i}" style="background:{c};color:{INK[c]};--r:{[-4,3,-2,4][i]}deg">{html.escape(w)}</span>')
els.append(f'''      <div id="chain" class="clip" data-start="{TS+23.14:.3f}" data-duration="{31.70-23.14:.3f}" data-track-index="2">
        <div class="links">{"".join(links)}</div>
        <div class="ribbon"><div class="rb-in"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><span class="rb-lab">PAHALA</span></div>
        <div class="akhirat">{cutout("akh", "HINGGA AKHIRAT", 70)}</div>
      </div>''')
for i, (s, w) in enumerate(USES):
    anim.append(f'      tl.from("#u{i}", {{scale: 0.2, rotation: -30, opacity: 0, duration: 0.25, ease: "back.out(2.6)"}}, {TS+s:.3f});')
anim.append(f'      tl.fromTo("#chain .ribbon", {{clipPath: "inset(0 100% 0 0)"}}, {{clipPath: "inset(0 0% 0 0)", duration: 1.3, ease: "power1.inOut"}}, {TS+29.36:.3f});')
anim.append(f'      tl.fromTo("#chain .rb-in", {{x: 0}}, {{x: 160, duration: 2.3, ease: "none"}}, {TS+29.36:.3f});')
anim.append(f'      tl.from("#akh .lt", {{y: -50, opacity: 0, rotation: "+=20", duration: 0.25, ease: "back.out(2.4)", stagger: 0.03}}, {TS+30.90:.3f});')
anim.append(f'      tl.to("#chain", {{opacity: 0, duration: 0.2}}, {TS+31.50:.3f});')

# --- section labels over the B-roll (speaker's own facts) ---
def label(lid, start, dur, rows, tag, top=150, size=100):
    body = "".join(cutout(f"{lid}r{i}", r, size) for i, r in enumerate(rows))
    t = f'<div class="tag">{html.escape(tag)}</div>' if tag else ""
    els.append(f'      <div id="{lid}" class="clip hl" style="top:{top}px" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="2">{body}{t}</div>')
    anim.append(f'      tl.from("#{lid} .lt", {{y: -60, rotation: "+=25", opacity: 0, duration: 0.28, ease: "back.out(2.4)", stagger: 0.035}}, {start+0.2:.3f});')
    if tag: anim.append(f'      tl.from("#{lid} .tag", {{scaleX: 0, duration: 0.3, ease: "power3.out"}}, {start+0.7:.3f});')
    anim.append(f'      tl.to("#{lid}", {{opacity: 0, duration: 0.25}}, {start+dur-0.25:.3f});')

label("lagih", 20.667, 5.0, ["AGIHAN"], "NASI AYAM & AIR", 170, 104)
label("lkursi", 71.967, 6.6, ["10 KURSI", "WAKAF"], "GRUP 2 DISEMBER", 150, 104)
label("lpintu", 78.900, 2.8, [], "DI PINTU 84", 260, 90)
label("lquran", 83.837, 8.5, ["16 NASKHAH", "AL-QURAN"], "MASJIDIL HARAM", 150, 96)

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Black&family=Abril+Fatface&family=Montserrat:wght@800;900&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      /* supporting copy: tidy paper strip */
      .cap {{ position: absolute; left: 60px; right: 60px; top: 1470px; height: 260px; display: flex; align-items: center; justify-content: center; z-index: 5; }}
      .strip {{ background: #F6EEDC; color: #1D2B53; padding: 20px 34px 22px; transform: rotate(-1deg); text-align: center;
                font-weight: 900; font-size: 50px; line-height: 1.18; box-shadow: 6px 8px 0 rgba(0,0,0,0.35); border-left: 12px solid #F47B20; }}
      .cl {{ white-space: nowrap; }}
      .chip {{ background: #FFD21F; padding: 0 10px; display: inline-block; transform: rotate(1deg); }}
      /* expressive headline: cut-paper letter blocks */
      .hl {{ position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 14px; z-index: 6; }}
      .cut {{ display: flex; justify-content: center; align-items: center; gap: 5px; }}
      .lt {{ display: inline-block; padding: 4px 12px 2px; line-height: 1.05; box-shadow: 5px 6px 0 rgba(0,0,0,0.38); }}
      .sp {{ display: inline-block; width: 26px; }}
      .tag {{ margin-top: 6px; background: #1D2B53; color: #fff; font-weight: 900; font-size: 46px; padding: 10px 28px; letter-spacing: 2px;
              transform-origin: 0 50%; box-shadow: 5px 6px 0 rgba(0,0,0,0.35); border-bottom: 8px solid #F47B20; }}
      /* analogy chain */
      #chain {{ position: absolute; left: 0; right: 0; top: 820px; height: 560px; z-index: 6; }}
      .links {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 16px 22px; padding: 0 70px; }}
      .link {{ display: inline-block; font-family: "Archivo Black"; font-size: 56px; padding: 8px 22px; transform: rotate(var(--r));
               box-shadow: 5px 6px 0 rgba(0,0,0,0.38); }}
      .ribbon {{ position: absolute; left: 0; width: 1080px; top: 250px; height: 96px; overflow: hidden; }}
      .rb-in {{ position: absolute; left: -100px; top: 0; height: 96px; width: 1600px; background: #1E7F5C; display: flex; align-items: center;
                gap: 44px; padding-left: 300px; box-shadow: 0 8px 0 rgba(0,0,0,0.3); }}
      .rb-lab {{ position: absolute; left: 40px; top: 0; height: 96px; display: flex; align-items: center; padding: 0 26px; background: #1D2B53; color: #fff;
                 font-family: "Anton"; font-size: 64px; letter-spacing: 3px; border-right: 10px solid #FFD21F; }}
      .rb-in i {{ display: inline-block; width: 0; height: 0; border-top: 26px solid transparent; border-bottom: 26px solid transparent; border-left: 40px solid #FFD21F; }}
      .akhirat {{ position: absolute; left: 0; right: 0; top: 380px; display: flex; justify-content: center; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.3f}" data-width="1080" data-height="1920">
{chr(10).join(els)}
      <audio id="mix" src="assets/mix_voiceonly.wav" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(anim)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page)
print("clips", len(CLIPS), "captions", len(CAPS), "total", TOTAL)
