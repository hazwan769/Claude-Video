# Generates index.html for "Susah bukan tanda Hina". All times are EDIT times (source - 0.50 s).
# Source: one continuous selfie take, 61.09 s. Edit = source 0.50-59.50 (head silence + falling camera removed).
import sys, html
OUT = sys.argv[1]
TOTAL = 59.00

# ---- captions: (start, [line | (time, line)], pos) ; [word] = gold highlight ; pos "b" bottom, "t" top
CAPS = [
 (0.00, ["ASSALAMUALAIKUM", (1.12, "WARAHMATULLAHI"), (1.72, "WABARAKATUH")], "b"),
 (2.20, ["ALHAMDULILLAH"], "b"),
 (3.50, ["SAYA SEKARANG", (5.10, "BARU LEPAS"), (6.36, "SOLAT SUBUH")], "b"),
 (7.10, ["DI PERKARANGAN", (8.74, "[TAWAF]")], "b"),
 (10.18, ["DI BELAKANG", (11.42, "SAYA NI"), (11.84, "ADANYA [KAABAH]")], "b"),
 (13.20, ["JADI", (13.98, "TUAN-TUAN"), (14.72, "PUAN-PUAN,"), (15.04, "INGAT")], "b"),
 (15.56, ["[SATU PERKARA]"], "b"),
 # 16.75-22.95: kinetic block B carries the words
 (22.95, ["SEDANGKAN", (23.52, "PARA [KEKASIH ALLAH]")], "b"),
 (24.58, ["PARA NABI,", (26.06, "PARA RASUL")], "b"),
 (26.96, ["MEREKA INI", (27.96, "LEBIH TINGGI"), (29.16, "[IMAN] DIA")], "t"),
 (29.78, ["DARIPADA KITA"], "t"),
 (30.52, ["MEREKA MENDAPAT", (32.12, "[UJIAN]")], "t"),
 (32.56, ["LEBIH [TERUK]", (33.36, "DARIPADA KITA")], "t"),
 (33.84, ["LEBIH [BERAT]", (34.54, "DARIPADA KITA")], "t"),
 (35.04, ["JADI KALAU", (36.24, "TUAN-TUAN")], "b"),
 (36.70, ["KITA SEMUA", (37.54, "SEKARANG NI")], "b"),
 (38.12, ["DALAM KEADAAN"], "t"),
 (42.50, ["ITU BUKAN TANDANYA", (43.82, "KITA [HINA]")], "t"),
 (45.25, ["TAPI ITU TANDANYA", (46.32, "TUAN-TUAN PUAN-PUAN")], "t"),
 # 47.26-50.50: block D/E carries "DIPILIH / MENJADI BAKAL / KEKASIH ALLAH"
 (50.50, ["INSYAALLAH", (50.92, "AMIN")], "b"),
 (51.36, ["SEMOGA YANG", (52.74, "DALAM KEADAAN"), (53.10, "SUSAH")], "b"),
 (53.60, ["MENJADI", (53.96, "[TETAMU ALLAH]"), (54.66, "SATU HARI NANTI")], "b"),
 (55.80, ["ASSALAMUALAIKUM", (56.42, "WARAHMATULLAHI"), (57.72, "WABARAKATUH")], "b"),
]
GAPS = [(16.75, 22.95), (48.10, 50.50)]   # spans with no caption card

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

def cap_end(k):
    s = CAPS[k][0]
    nxt = CAPS[k+1][0] if k + 1 < len(CAPS) else TOTAL - 0.10
    for a, b in GAPS:
        if s < a < nxt: return a
    return nxt

caps = []; anim = []
for k, (s, lines, pos) in enumerate(CAPS):
    e = cap_end(k); inner = ""
    for j, ln in enumerate(lines):
        t, txt = (s, ln) if isinstance(ln, str) else ln
        inner += f'<div class="ln l{j}">{render_text(txt)}</div>'
        anim.append(f'tl.fromTo("#c{k} .l{j}", {{scale: 0.8, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.16, ease: "back.out(2)"}}, {t:.2f});')
    caps.append(f'<div id="c{k}" class="clip cap {pos}" data-layout-allow-on-face data-start="{s:.2f}" data-duration="{e-s:.2f}" data-track-index="3"><div class="cap-in">{inner}</div></div>')

A = lambda s: anim.append(s)

# ---- camera: punch-ins (approved c, g). Single take, so these are slow pushes, not cuts.
A('tl.fromTo("#v0", {scale: 1}, {scale: 1.08, duration: 2.8, ease: "sine.inOut"}, 13.20);')   # "ingat satu perkara"
A('tl.to("#v0", {scale: 1, duration: 0.5, ease: "power2.inOut"}, 16.95);')                     # reset under the dim of block B
A('tl.to("#v0", {scale: 1.08, duration: 0.7, ease: "power2.out"}, 45.25);')                   # "tapi itu tandanya"
A('tl.to("#v0", {scale: 1, duration: 0.7, ease: "power2.inOut"}, 50.50);')

# ---- dim / gradient helpers
A('tl.to("#dim", {opacity: 0.66, duration: 0.35}, 16.75); tl.to("#dim", {opacity: 0, duration: 0.35}, 22.90);')
A('tl.to("#grad", {opacity: 1, duration: 0.4}, 27.70); tl.to("#grad", {opacity: 0, duration: 0.4}, 35.15);')
A('tl.to("#grad", {opacity: 1, duration: 0.4}, 38.00); tl.to("#grad", {opacity: 0, duration: 0.4}, 50.55);')

A('tl.to("#hook", {opacity: 0, y: -16, duration: 0.3}, 6.65);')

# ---- (b) location tag + arrow to the Kaabah the speaker refers to
A('tl.fromTo("#tag", {y: -24, opacity: 0}, {y: 0, opacity: 1, duration: 0.3, ease: "power2.out"}, 7.80);')
A('tl.to("#tag", {opacity: 0, duration: 0.3}, 13.20);')
A('tl.fromTo("#kb .kbl", {y: 16, opacity: 0}, {y: 0, opacity: 1, duration: 0.25, ease: "power2.out"}, 12.30);')
A('tl.fromTo("#kb path", {strokeDashoffset: 160}, {strokeDashoffset: 0, duration: 0.35, ease: "power2.out"}, 12.40);')
A('tl.to("#kb", {opacity: 0, duration: 0.3}, 13.90);')

# ---- (d) block B: the "persamaan putus". SUSAH -> HINA link is drawn, then breaks on "bukan".
def pair(side, w1, t_in, t_line, t_bukan, t_bermakna, t_w2):
    p = f"#b{side}"
    A(f'tl.fromTo("{p} .top", {{y: 50, opacity: 0, scale: 1.15}}, {{y: 0, opacity: 1, scale: 1, duration: 0.35, ease: "power3.out"}}, {t_in:.2f});')
    A(f'tl.fromTo("{p} .sa", {{scaleY: 0}}, {{scaleY: 1, duration: 0.18, ease: "none"}}, {t_line:.2f});')
    A(f'tl.fromTo("{p} .sb", {{scaleY: 0}}, {{scaleY: 1, duration: 0.18, ease: "none"}}, {t_line+0.18:.2f});')
    # snap: the two halves break apart and drift
    A(f'tl.to("{p} .sa", {{rotation: -14, x: -18, opacity: 0.45, duration: 0.3, ease: "back.out(3)"}}, {t_bukan:.2f});')
    A(f'tl.to("{p} .sb", {{rotation: 16, x: 22, y: 26, opacity: 0.3, duration: 0.45, ease: "power2.out"}}, {t_bukan:.2f});')
    A(f'tl.fromTo("{p} .m1", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.18, ease: "back.out(2.5)"}}, {t_bukan:.2f});')
    A(f'tl.fromTo("{p} .m2", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.18, ease: "back.out(2.5)"}}, {t_bermakna:.2f});')
    # the second word lands detached: muted, tilted, no longer on the line
    A(f'tl.fromTo("{p} .bot", {{y: -40, opacity: 0, rotation: 0}}, {{y: 14, opacity: 0.55, rotation: {6 if side=="L" else -6}, duration: 0.5, ease: "power2.out"}}, {t_w2:.2f});')
pair("L", "SUSAH", 17.40, 17.72, 18.06, 18.44, 19.32)
A('tl.to("#bL", {x: -70, opacity: 0, duration: 0.3, ease: "power2.in"}, 20.15);')
pair("R", "SENANG", 20.45, 20.62, 20.96, 21.36, 22.04)
A('tl.to("#kB", {opacity: 0, duration: 0.3}, 22.90);')

# ---- (e) block C: IMAN rises above the KITA baseline; UJIAN sinks below it and grows heavier.
A('tl.fromTo("#base", {scaleX: 0}, {scaleX: 1, duration: 0.4, ease: "power2.out"}, 27.70);')
A('tl.fromTo("#iman", {y: 160, opacity: 0}, {y: 0, opacity: 1, duration: 1.2, ease: "power2.out"}, 27.96);')
A('tl.fromTo("#ibar", {scaleY: 0}, {scaleY: 1, duration: 1.2, ease: "power2.out"}, 27.96);')
A('tl.fromTo("#kita", {opacity: 0, x: 20}, {opacity: 1, x: 0, duration: 0.25}, 29.78);')
A('tl.fromTo("#ujian", {y: -30, opacity: 0, fontWeight: 300}, {y: 0, opacity: 1, fontWeight: 300, duration: 0.3, ease: "power2.out"}, 32.12);')
A('tl.to("#ujian", {fontWeight: 650, y: 70, duration: 0.45, ease: "power2.in"}, 32.74);')
A('tl.fromTo("#ubar", {scaleY: 0}, {scaleY: 0.5, duration: 0.45, ease: "power2.in"}, 32.74);')
A('tl.to("#ujian", {fontWeight: 900, y: 128, scale: 1.04, duration: 0.42, ease: "power2.in"}, 34.12);')
A('tl.to("#ubar", {scaleY: 1, duration: 0.42, ease: "power2.in"}, 34.12);')
A('tl.fromTo("#ujian .sq", {scaleY: 1}, {scaleY: 0.9, duration: 0.08, yoyo: true, repeat: 1}, 34.54);')
A('tl.to("#kC", {opacity: 0, duration: 0.3}, 35.10);')

# ---- (f)+(g) block D/E: the list of hardships stacks, gets bundled, a tag "HINA" hangs on it,
# then the same tag flips to "DIPILIH": same situation, the sign is read differently.
for j, t in enumerate([38.66, 39.36, 40.54, 41.76]):
    A(f'tl.fromTo("#li{j}", {{x: -60, opacity: 0}}, {{x: 0, opacity: 1, duration: 0.22, ease: "power3.out"}}, {t:.2f});')
A('tl.to("#list", {scale: 0.62, duration: 0.45, ease: "power2.inOut"}, 42.50);')
A('tl.fromTo("#box", {opacity: 0, scale: 1.08}, {opacity: 1, scale: 1, duration: 0.35}, 42.70);')
A('tl.fromTo("#hang", {rotation: -28, opacity: 0}, {rotation: 0, opacity: 1, duration: 0.9, ease: "elastic.out(1, 0.45)"}, 44.10);')
A('tl.to("#face-a", {scaleX: 0, duration: 0.16, ease: "power2.in"}, 47.20);')
A('tl.fromTo("#face-b", {scaleX: 0}, {scaleX: 1, duration: 0.2, ease: "power2.out"}, 47.36);')
A('tl.to(["#list", "#box"], {opacity: 0.45, duration: 0.3}, 47.30);')
A('tl.fromTo("#e1", {y: 20, opacity: 0}, {y: 0, opacity: 1, duration: 0.2}, 48.16);')
A('tl.fromTo("#e2", {y: 20, opacity: 0}, {y: 0, opacity: 1, duration: 0.25}, 49.45);')
A('tl.to("#kDE", {opacity: 0, duration: 0.3}, 50.50);')
A('tl.to("#dim", {opacity: 1, duration: 0.6}, 58.40);')

PIN = '<svg viewBox="0 0 24 24"><path fill="#F2C14E" d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'

def bcol(side, w1, w2):
    return f'''<div id="b{side}" class="bcol {side}">
          <div class="bw top">{w1}</div>
          <div class="link"><div class="seg sa"></div><div class="seg sb"></div></div>
          <div class="mid"><span class="m1">BUKAN</span><span class="m2">BERMAKNA</span></div>
          <div class="bw bot">{w2}</div>
        </div>'''

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300..900&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; color: #fff; }}
      /* Safe area shared by TikTok, Reels and Shorts on 1080x1920: y 288-1248, x 120-888 (x 120-780 below y 840). */
      #v0 {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 38%; }}
      #dim {{ position: absolute; inset: 0; background: #07080b; opacity: 0; z-index: 1; }}
      #grad {{ position: absolute; left: 0; right: 0; bottom: 0; height: 1400px; opacity: 0; z-index: 1;
               background: linear-gradient(to bottom, rgba(7,8,11,0) 0%, rgba(7,8,11,0.68) 18%, rgba(7,8,11,0.86) 45%, rgba(7,8,11,0.9) 100%); }}
      /* captions: bottom set ends at y 1245 inside x 120-780; top set starts at y 290 inside x 120-888 */
      .cap {{ position: absolute; left: 120px; width: 660px; height: 300px; display: flex; justify-content: center; z-index: 5; }}
      .cap.b {{ top: 945px; align-items: flex-end; }}
      .cap.t {{ top: 304px; width: 768px; align-items: flex-start; }} .cap.t .cap-in {{ font-size: 56px; }}
      .cap-in {{ text-align: center; font-weight: 900; font-size: 60px; line-height: 1.1; letter-spacing: 0.3px;
                 -webkit-text-stroke: 9px #000; paint-order: stroke fill; text-shadow: 0 5px 16px rgba(0,0,0,0.5); }}
      .ln {{ display: block; white-space: nowrap; }}
      .hl {{ color: #F2C14E; }}
      /* opening line, quoted from the speaker (16.76 s source), for the first frame / cover */
      #hook {{ position: absolute; left: 120px; width: 768px; top: 300px; text-align: center; z-index: 6; font-weight: 900; line-height: 1.04;
               -webkit-text-stroke: 10px #000; paint-order: stroke fill; text-shadow: 0 6px 18px rgba(0,0,0,0.5); }}
      #hook .h1 {{ font-size: 74px; }} #hook .h2 {{ font-size: 74px; color: #F2C14E; }}
      /* (b) location */
      #tag {{ position: absolute; top: 300px; left: 120px; z-index: 6; }}
      #tag .pill {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 12px 18px; border-radius: 999px;
                   background: rgba(0,0,0,0.6); font-weight: 800; font-size: 34px; letter-spacing: 1px; }}
      #tag svg {{ width: 34px; height: 34px; }}
      #kb {{ position: absolute; left: 650px; top: 560px; width: 230px; height: 190px; z-index: 6; }}
      #kb .kbl {{ position: absolute; left: 0; top: 118px; padding: 8px 20px; border-radius: 14px; background: rgba(0,0,0,0.66);
                  font-weight: 900; font-size: 38px; letter-spacing: 3px; color: #F2C14E; }}
      #kb svg {{ position: absolute; left: 0; top: 0; width: 230px; height: 190px; overflow: visible; }}
      #kb path {{ fill: none; stroke: #F2C14E; stroke-width: 6; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 160; }}
      /* (d) block B: one column centred on x 450, y 330-860 */
      #kB {{ position: absolute; inset: 0; z-index: 4; }}
      .bcol {{ position: absolute; top: 330px; left: 120px; width: 660px; height: 560px; display: flex; flex-direction: column; align-items: center; }}
      .bw {{ font-weight: 900; font-size: 96px; letter-spacing: -1px; line-height: 1; }}
      .bw.top {{ color: #fff; }}
      .bw.bot {{ color: #b9bcc4; margin-top: 10px; }}
      .link {{ position: relative; width: 8px; height: 300px; margin-top: 20px; }}
      .seg {{ position: absolute; left: 0; width: 8px; height: 150px; background: #F2C14E; border-radius: 4px; transform-origin: 50% 0%; }}
      .sa {{ top: 0; }} .sb {{ top: 150px; }}
      .mid {{ position: absolute; top: 196px; left: 0; width: 660px; display: flex; flex-direction: column; align-items: center; gap: 6px; }}
      .mid span {{ display: block; font-weight: 800; font-size: 40px; letter-spacing: 6px; color: #F2C14E; background: rgba(7,8,11,0.85); padding: 4px 14px; }}
      /* (e) block C: KITA baseline at y 1000 */
      #kC {{ position: absolute; inset: 0; z-index: 4; }}
      #base {{ position: absolute; left: 140px; width: 620px; top: 1000px; height: 4px; background: rgba(255,255,255,0.7); transform-origin: 0 50%; }}
      #kita {{ position: absolute; left: 676px; top: 956px; font-weight: 800; font-size: 32px; letter-spacing: 4px; color: rgba(255,255,255,0.85); }}
      #ibar {{ position: absolute; left: 293px; top: 836px; width: 14px; height: 164px; background: #F2C14E; transform-origin: 50% 100%; border-radius: 7px 7px 0 0; }}
      #iman {{ position: absolute; left: 120px; width: 360px; top: 742px; text-align: center; font-weight: 900; font-size: 86px; line-height: 1; color: #F2C14E; }}
      #ubar {{ position: absolute; left: 593px; top: 1004px; width: 14px; height: 130px; background: #d9dbe0; transform-origin: 50% 0%; border-radius: 0 0 7px 7px; }}
      #ujian {{ position: absolute; left: 420px; width: 360px; top: 1022px; text-align: center; font-size: 82px; line-height: 1; color: #fff; }}
      #ujian .sq {{ display: inline-block; transform-origin: 50% 100%; }}
      /* (f)+(g) block D/E: y 722-1215, centred on x 450 */
      #kDE {{ position: absolute; inset: 0; z-index: 4; }}
      #list {{ position: absolute; left: 120px; width: 660px; top: 740px; transform-origin: 50% 0%; text-align: center; }}
      #list div {{ font-weight: 900; font-size: 56px; line-height: 66px; white-space: nowrap; -webkit-text-stroke: 7px #000; paint-order: stroke fill; }}
      #box {{ position: absolute; left: 230px; width: 440px; top: 722px; height: 200px; border: 4px solid rgba(255,255,255,0.75); border-radius: 20px; }}
      #hang {{ position: absolute; left: 250px; width: 400px; top: 922px; height: 160px; transform-origin: 50% 0%; }}
      #hang .str {{ position: absolute; left: 198px; top: 0; width: 4px; height: 36px; background: rgba(255,255,255,0.75); }}
      #hang .card {{ position: absolute; left: 0; top: 36px; width: 400px; height: 116px; border-radius: 18px; display: flex; align-items: center;
                     justify-content: center; font-weight: 900; font-size: 72px; letter-spacing: 2px; }}
      #face-a {{ background: #2a2c31; color: #b4b7bf; border: 3px solid #4a4d55; }}
      #face-b {{ background: #F2C14E; color: #14110a; transform: scaleX(0); }}
      #e1, #e2 {{ position: absolute; left: 120px; width: 660px; text-align: center; font-weight: 900; white-space: nowrap; }}
      #e1 {{ top: 1090px; font-size: 40px; letter-spacing: 3px; color: #fff; }}
      #e2 {{ top: 1140px; font-size: 60px; color: #F2C14E; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
      <video id="v0" class="clip" src="footage_voiceclean.mp4" playsinline data-start="0" data-duration="{TOTAL:.2f}" data-media-start="0" data-track-index="0" data-has-audio="true" data-layout-allow-overflow></video>
      <div id="dim" class="clip" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="1"></div>
      <div id="grad" class="clip" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="2"></div>
      {chr(10).join("      " + c for c in caps).strip()}
      <div id="hook" class="clip" data-start="0" data-duration="7.00" data-track-index="10"><div class="h1">SUSAH BUKAN</div><div class="h2">BERMAKNA HINA</div></div>
      <div id="tag" class="clip" data-start="7.80" data-duration="5.70" data-track-index="4"><div class="pill">{PIN}PERKARANGAN TAWAF</div></div>
      <div id="kb" class="clip" data-start="12.30" data-duration="1.95" data-track-index="5">
        <div class="kbl">KAABAH</div>
        <svg viewBox="0 0 230 190"><path d="M112 112 C 118 84, 108 52, 112 14 M 92 36 L 112 12 L 132 36" /></svg>
      </div>
      <div id="kB" class="clip" data-start="16.75" data-duration="6.50" data-track-index="6">
        {bcol("L", "SUSAH", "HINA")}
        {bcol("R", "SENANG", "MULIA")}
      </div>
      <div id="kC" class="clip" data-start="27.70" data-duration="7.75" data-track-index="7">
        <div id="base"></div><div id="kita">KITA</div>
        <div id="ibar"></div><div id="iman">IMAN</div>
        <div id="ubar"></div><div id="ujian"><span class="sq">UJIAN</span></div>
      </div>
      <div id="kDE" class="clip" data-start="38.12" data-duration="12.70" data-track-index="8">
        <div id="list"><div id="li0">SUSAH</div><div id="li1">MISKIN</div><div id="li2">TAK ADA HARTA</div><div id="li3">TAK CUKUP MAKAN</div></div>
        <div id="box"></div>
        <div id="hang"><div class="str"></div><div class="card" id="face-a">HINA</div><div class="card" id="face-b">DIPILIH</div></div>
        <div id="e1">MENJADI BAKAL</div><div id="e2">KEKASIH ALLAH</div>
      </div>
      <audio id="music" src="assets/music_sad.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="9" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join("      " + a for a in anim)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page)
print("captions:", len(CAPS), "tweens:", len(anim))
