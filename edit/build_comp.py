# Generates index.html for the Tips Berdoa edit. Times are EDIT times (after pause cuts).
import sys, html
OUT = sys.argv[1]
TOTAL = 52.89
# footage segments: (edit_start, src_start, duration, scale)
SEGS = [(0.00, 1.86, 0.94, 1.00), (0.94, 3.60, 8.70, 1.10), (9.64, 12.86, 43.25, 1.00)]
# captions: (start, text) ; [word] = yellow highlight ; {BIG} marks the approved (a) "besar-besar" grow
# each card: (start, [line, ...]); a line is "text" (appears at card start) or (time, "text") (pops in on its word)
CAPS = [
 (0.00,["ASSALAMUALAIKUM"]),
 (0.74,["SAHABAT-SAHABAT",(1.92,"SEMUA")]),
 (2.10,["KALAU KITA",(2.78,"NAK MINTA"),(3.28,"DENGAN ALLAH")]),
 (3.74,["KENA MINTA",(4.70,"SESUATU YANG"),(5.86,"[MUSTAHIL]")]),
 (6.52,["YANG","{BESAR-BESAR}"]),
 (7.32,["SEBAB APA?"]),
 (8.06,["SEBAB ALLAH SUKA",(9.24,"TUNJUKKAN")]),
 (10.36,["YANG BAHAWA",(11.00,"DIA TU")]),
 (11.74,["YANG",(12.24,"[MAHA BERKUASA]")]),
 (13.32,["YANG",(13.56,"[MAHA KAYA]")]),
 (14.22,["JADI KALAU",(14.88,"KITA MINTA")]),
 (15.50,["SESUATU YANG",(16.08,"[MUSTAHIL]")]),
 (16.52,["MUSTAHIL",(17.00,"BAGI KITA")]),
 (17.56,["[TAK MUSTAHIL]",(18.12,"BAGI ALLAH")]),
 (18.66,["MAKA ALLAH AKAN",(19.50,"SUKA TUNJUK")]),
 (20.56,["BAHAWA DIA",(21.68,"[MAHA BERKUASA]")]),
 (22.40,["UNTUK BAGI",(24.14,"APA YANG KITA NAK")]),
 (24.82,["ITU YANG PERTAMA",(25.50,"[YANG KEDUA]")]),
 (26.22,["ALLAH AKAN BAGI"]),
 (27.40,["ALLAH AKAN",(27.80,"[MAKBULKAN]"),(28.32,"DOA KITA")]),
 (28.68,["SEBAB ALLAH",(29.22,"TAK PERNAH"),(29.64,"[MUNGKIR JANJI]")]),
 (30.32,["ALLAH KATA"]),
 (31.54,["MINTA DENGAN DIA",(32.40,"DAN DIA AKAN"),(33.00,"[MAKBULKAN]")]),
 (33.48,["ITU YANG KEDUA",(34.28,"[YANG KETIGA]")]),
 (34.96,["APABILA",(35.78,"KITA MINTA")]),
 (36.28,["SESUATU",(36.64,"YANG BESAR"),(37.08,"DARIPADA ALLAH")]),
 (37.64,["ALLAH SUKA",(38.20,"TUNJUKKAN")]),
 (38.94,["BAHAWA DIA",(39.84,"YANG [MAHA KAYA]")]),
 (40.70,["JADI",(41.30,"SELAMAT [BERDOA]")]),
 (43.14,["DAN SEKARANG",(43.74,"SAYA BERADA")]),
 (44.32,["DI HADAPAN",(45.52,"[KAABAH]")]),
 (46.02,["SEMOGA YANG",(47.38,"TENGOK VIDEO NI")]),
 (48.72,["SEMOGA DIA",(49.70,"JEMPUT")]),
 (50.06,["MENJADI",(50.24,"[TETAMU ALLAH]")]),
 (50.82,["ASSALAMUALAIKUM"]),
]
TAG = (44.32, 48.72)  # location tag "Di hadapan Kaabah" (quotes the speaker's own words)

def render_text(t):
    out=[]; i=0
    while i < len(t):
        if t[i] in "[{":
            close = "]" if t[i]=="[" else "}"; j=t.index(close,i)
            cls = "hl" if t[i]=="[" else "hl big"
            out.append(f'<span class="{cls}">{html.escape(t[i+1:j])}</span>'); i=j+1
        else:
            j=i
            while j<len(t) and t[j] not in "[{": j+=1
            out.append(html.escape(t[i:j])); i=j
    return "".join(out)

vids=[]
for k,(es,ss,d,sc) in enumerate(SEGS):
    vids.append(f'      <video id="v{k}" class="clip seg" src="footage_voiceboost.mp4" playsinline data-start="{es:.2f}" data-duration="{d:.2f}" data-media-start="{ss:.2f}" data-track-index="0" data-has-audio="true" data-layout-allow-overflow style="transform: scale({sc}); transform-origin: 50% 32%;"></video>')
caps=[]; anim=[]
for k,(s,lines) in enumerate(CAPS):
    e = CAPS[k+1][0] if k+1 < len(CAPS) else TOTAL
    inner=""
    for j,ln in enumerate(lines):
        t,txt = (s,ln) if isinstance(ln,str) else ln
        inner += f'<div class="ln l{j}">{render_text(txt)}</div>'
        anim.append(f'      tl.fromTo("#c{k} .l{j}", {{scale: 0.78, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.16, ease: "back.out(2.2)"}}, {t:.2f});')
        if "{" in txt:
            # approved (a): "BESAR-BESAR" grows wider than the line as the word is spoken (6.78-7.32)
            anim.append(f'      tl.fromTo("#c{k} .big", {{scale: 1}}, {{scale: 1.55, duration: 0.5, ease: "power3.out"}}, {s+0.24:.2f});')
    caps.append(f'      <div id="c{k}" class="clip cap" data-layout-allow-safe-zone data-layout-allow-on-face data-start="{s:.2f}" data-duration="{e-s:.2f}" data-track-index="1"><div class="cap-in">{inner}</div></div>')
tag_anim = f'''      tl.fromTo("#tag", {{y: -24, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.3, ease: "power2.out"}}, {TAG[0]:.2f});
      tl.to("#tag", {{opacity: 0, duration: 0.25}}, {TAG[1]-0.25:.2f});'''

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .cap {{ position: absolute; left: 50px; right: 50px; top: 1290px; height: 280px; display: flex; align-items: center; justify-content: center; z-index: 5; }}
      .cap-in {{ text-align: center; font-weight: 900; font-size: 74px; line-height: 1.08; color: #fff; letter-spacing: 0.5px;
                 -webkit-text-stroke: 11px #000; paint-order: stroke fill; text-shadow: 0 6px 18px rgba(0,0,0,0.55); }}
      .ln {{ display: block; white-space: nowrap; }}
      .hl {{ color: #FFD21F; display: inline-block; }}
      .big {{ transform-origin: 50% 60%; }}
      #tag {{ position: absolute; top: 230px; left: 0; right: 0; display: flex; justify-content: center; z-index: 6; }}
      #tag .pill {{ display: flex; align-items: center; gap: 14px; padding: 16px 30px 16px 24px; border-radius: 999px;
                   background: rgba(0,0,0,0.55); color: #fff; font-weight: 800; font-size: 44px; }}
      #tag svg {{ width: 40px; height: 40px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
{chr(10).join(caps)}
      <audio id="music" src="assets/music_calm.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="3" data-volume="1"></audio>
      <div id="tag" class="clip" data-start="{TAG[0]:.2f}" data-duration="{TAG[1]-TAG[0]:.2f}" data-track-index="2">
        <div class="pill"><svg viewBox="0 0 24 24"><path fill="#FFD21F" d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>Di hadapan Kaabah</div>
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(anim)}
{tag_anim}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT,"w").write(page)
print("captions:",len(CAPS))
