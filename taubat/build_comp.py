# Generates index.html for "Taubat Seorang Pendosa". All times below are SOURCE times (original take);
# e() maps them to EDIT time after the approved pause cuts.
import sys, html
OUT = sys.argv[1]

# --- approved cuts (A) --------------------------------------------------------------------------
# source segments kept: 0.55-22.25 | 23.30-103.25 | 103.70-121.30 (pause + stumble removed at 22.25-23.30,
# pause at 103.25-103.70). Cut points were set from the audio envelope, not only Whisper timestamps.
KEEP = [(0.55, 22.25), (23.30, 103.25), (103.70, 121.30)]
def e(s):
    t = 0.0
    for a, b in KEEP:
        if s < a: return round(t, 3)          # inside a removed gap: snap to the next kept frame
        if s <= b: return round(t + s - a, 3)
        t += b - a
    return round(t, 3)
TOTAL = e(121.30)
# video clips: (src_start, src_end, scale). Punch-in 1.10x right after each cut hides the jump; it eases
# back to 1.00x on a sentence boundary (27.32 "Jadi tuan-tuan", 111.18 "Bahkan tuan-tuan").
CLIPS = [(0.55, 22.25, 1.00), (23.30, 27.32, 1.10), (27.32, 103.25, 1.00), (103.70, 111.18, 1.10), (111.18, 121.30, 1.00)]

# --- full subtitles (corrected spelling) ---------------------------------------------------------
# (source start, text). 89.12 "Bila" and 93.42 "sebak" confirmed in review.
SUBS = [
 (0.74, "Assalamualaikum sahabat semua."),
 (1.88, "Sekarang saya berada di Jabal Rahmah."),
 (3.66, "Di belakang saya Jabal Rahmah."),
 (5.34, "Okay. So ada orang tanya,"),
 (7.38, "“Ustaz, saya takut nak pergi Tanah Suci."),
 (10.04, "Saya ni banyak dosa. Nanti saya kena azab.”"),
 (12.80, "Tuan-tuan, puan-puan, sahabat semua."),
 (15.04, "Kalau kita rasa kita banyak dosa,"),
 (16.92, "lagi layak untuk kita pergi Tanah Suci."),
 (19.02, "Sebab apa? Kita banyak dosa"),
 (20.40, "untuk minta ampun, dan kita nak"),
 (23.30, "minta ampun di tempat yang paling baik,"),
 (25.26, "paling suci, iaitu di depan Kaabah."),
 (27.32, "Jadi tuan-tuan, puan-puan, jangan risau."),
 (30.00, "Ya, kalaulah kita ni rasa kita banyak dosa,"),
 (32.70, "maka lebih layak untuk kita minta ampun."),
 (35.04, "Kerana apa? Kerana kasih sayang Allah itu"),
 (37.22, "dan Maha Pengampun yang Allah itu lebih luas."),
 (40.88, "Bahkan kalau kita terlalu kononnya nak rendah diri,"),
 (44.76, "akhirnya kita hanya sekadar"),
 (47.36, "minta orang kata apa, rasa berdosa,"),
 (49.12, "tapi kita pun tak datang ke sini."),
 (50.82, "Dan akhirnya sampai ke sudah tak datang ke Tanah Suci."),
 (53.50, "Itu yang pertama."),
 (54.28, "Yang kedua, “Ustaz, saya ni banyak dosa."),
 (57.40, "Takut nak minta macam-macam dengan Allah.”"),
 (60.30, "Jadi tuan-tuan, puan-puan, kerana banyak dosa itu,"),
 (63.44, "Alhamdulillah, kita rasa banyak dosa itu"),
 (65.30, "tandanya kita masih ada iman."),
 (66.96, "Jadi, lebih layak untuk kita minta dengan Allah"),
 (70.14, "kerana kita banyak dosa."),
 (71.28, "Jangan kerana kita rasa konon-konon nak rendah diri."),
 (74.46, "Allah dah bagi hidayah,"),
 (76.02, "kita tengok Kaabah, kita rasa sedih,"),
 (77.98, "kita dengar Labbaik Allahumma Labbaik,"),
 (80.08, "kita rasa sedih."),
 (80.80, "Itu tandanya kita sudah dipanggil."),
 (82.84, "Alhamdulillah, dah dapat hidayah."),
 (84.62, "Tetapi Iblis, dia dah berjaya"),
 (87.96, "menyesatkan kita dah lama."),
 (89.12, "Bila Allah bagi hidayah, kita rasa rindu"),
 (91.50, "nak ke Tanah Suci, kita rasa sedih,"),
 (93.42, "kita rasa sebak ke Tanah Suci."),
 (95.44, "Alhamdulillah, itu namanya hidayah dah sampai."),
 (97.38, "Tetapi, satu lagi Iblis datang"),
 (100.84, "untuk menguji manusia, iaitu"),
 (103.85, "berasa putus harap dengan Allah,"),
 (105.52, "konon-konon buat ayat, apa dia?"),
 (107.58, "“Saya ni banyak dosa,"),
 (109.10, "malu nak minta bukan-bukan dengan Allah.”"),
 (111.18, "Bahkan tuan-tuan, puan-puan,"),
 (112.26, "taubat seorang pendosa itu lebih nikmat"),
 (116.16, "daripada orang yang rasa dia lebih baik,"),
 (118.36, "tak pernah buat dosa apapun."),
 (120.05, "Assalamualaikum."),
]
SUB_END = {(118.36): 119.95, (120.05): 120.95}  # explicit ends where a pause follows

import re
def esc(t):
    t = html.escape(t.lstrip("*"))
    return re.sub(r"(\S+-\S+)", r'<span class="nw">\1</span>', t)

vids = []
for k, (a, b, sc) in enumerate(CLIPS):
    vids.append(f'      <video id="v{k}" class="clip seg" src="footage_video.mp4" muted playsinline data-start="{e(a):.3f}" data-duration="{e(b)-e(a):.3f}" data-media-start="{a:.2f}" data-track-index="0" data-has-audio="false" data-layout-allow-overflow style="transform: scale({sc}); transform-origin: 50% 32%;"></video>')

subs = []; anim = []
for k, (s, txt) in enumerate(SUBS):
    st = e(s)
    en = e(SUB_END[s]) if s in SUB_END else (e(SUBS[k + 1][0]) if k + 1 < len(SUBS) else TOTAL)
    subs.append(f'      <div id="s{k}" class="clip sub" data-layout-allow-safe-zone data-layout-allow-on-face data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="1"><div class="sub-in">{esc(txt)}</div></div>')
    anim.append(f'      tl.fromTo("#s{k} .sub-in", {{opacity: 0, y: 8}}, {{opacity: 1, y: 0, duration: 0.12, ease: "power1.out"}}, {st:.3f});')

# --- keyword beats (B) ---------------------------------------------------------------------------
def beat(id_, s0, s1, body):
    a, b = e(s0), e(s1)
    return a, b, f'      <div id="{id_}" class="clip kw" data-layout-allow-on-face data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="2">{body}</div>'
beats = []; banim = []
def T(s): return f"{e(s):.3f}"

# B1 location label (3.66 "Di belakang saya Jabal Rahmah")
a, b, h = beat("loc", 3.66, 5.30, '''<div class="pill"><svg viewBox="0 0 24 24"><path fill="#F2C14E" d="M12 2C8.1 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3.1-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>Jabal Rahmah</div>
        <svg class="pointer" viewBox="0 0 300 260"><path d="M20 10 C 120 30, 220 90, 260 220" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-dasharray="14 12"/><path d="M236 200 L262 228 L276 192" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>''')
beats.append(h)
banim += [f'      tl.fromTo("#loc .pill", {{y: -20, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.3, ease: "power2.out"}}, {T(3.66)});',
          f'      tl.fromTo("#loc .pointer", {{opacity: 0, clipPath: "inset(0 100% 0 0)"}}, {{opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power1.out"}}, {T(4.10)});',
          f'      tl.to("#loc", {{opacity: 0, duration: 0.25}}, {e(5.30)-0.25:.3f});']

# B2 "banyak dosa" -> arrow flips -> LAGI LAYAK (15.04-19.0)
a, b, h = beat("layak", 16.20, 19.00, '''<div class="reason"><span class="arw"><svg viewBox="0 0 40 40"><path d="M20 6 V32 M9 22 L20 33 L31 22" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>banyak dosa</div>
        <div class="kw-big">LAGI LAYAK</div>''')
beats.append(h)
banim += [f'      tl.fromTo("#layak .reason", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.25}}, {T(16.20)});',
          f'      tl.to("#layak .arw", {{rotation: 180, color: "#F2C14E", duration: 0.45, ease: "back.out(2)"}}, {e(17.26)-0.15:.3f});',
          f'      tl.fromTo("#layak .kw-big", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.28, ease: "back.out(2.2)"}}, {T(17.26)});',
          f'      tl.to("#layak", {{opacity: 0, duration: 0.3}}, {e(19.00)-0.3:.3f});']

# B3 dot (dosa) inside a growing ring of light -> LEBIH LUAS (36.18-40.7)
a, b, h = beat("luas", 36.18, 40.70, '''<svg class="full" viewBox="0 0 1080 1920"><defs><filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0b1830" flood-opacity="0.6"/></filter><radialGradient id="glow"><stop offset="0" stop-color="#FFE7A8" stop-opacity="0.32"/><stop offset="0.7" stop-color="#FFE7A8" stop-opacity="0.10"/><stop offset="1" stop-color="#FFE7A8" stop-opacity="0"/></radialGradient></defs>
          <circle class="halo" cx="540" cy="330" r="60" fill="url(#glow)"/>
          <circle class="ring" cx="540" cy="330" r="60" fill="none" stroke="#F2C14E" stroke-width="7" filter="url(#sh)"/>
          <circle class="dot" cx="540" cy="330" r="15" fill="#2a2a2a" stroke="#fff" stroke-width="3"/></svg>
        <div class="kw-big">LEBIH LUAS</div>''')
beats.append(h)
banim += [f'      tl.fromTo("#luas .dot", {{opacity: 0, scale: 0, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.3}}, {T(36.18)});',
          f'      tl.fromTo("#luas .ring", {{attr: {{r: 22}}}}, {{attr: {{r: 1500}}, duration: {e(40.20)-e(37.56):.3f}, ease: "sine.in"}}, {T(37.56)});',
          f'      tl.fromTo("#luas .ring", {{opacity: 0}}, {{opacity: 1, duration: 0.35}}, {T(37.56)});',
          f'      tl.fromTo("#luas .halo", {{attr: {{r: 22}}}}, {{attr: {{r: 1500}}, duration: {e(40.20)-e(37.56):.3f}, ease: "sine.in"}}, {T(37.56)});',
          f'      tl.to("#luas .dot", {{opacity: 0.35, duration: 1.0}}, {T(38.94)});',
          f'      tl.fromTo("#luas .kw-big", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.28, ease: "back.out(2.2)"}}, {T(39.80)});',
          f'      tl.to("#luas", {{opacity: 0, duration: 0.3}}, {e(40.70)-0.3:.3f});']

# B4 point markers 1 / 2 (53.50 "Itu yang pertama", 54.28 "Yang kedua")
a, b, h = beat("num", 53.50, 59.90, '''<div class="badge"><span class="n1">1</span><span class="n2">2</span></div>''')
beats.append(h)
banim += [f'      tl.fromTo("#num .badge", {{scale: 0.5, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2)"}}, {T(53.50)});',
          f'      tl.set("#num .n2", {{opacity: 0}}, {T(53.50)});',
          f'      tl.to("#num .badge", {{rotationY: 90, duration: 0.15, ease: "power1.in"}}, {e(54.28)-0.15:.3f});',
          f'      tl.set("#num .n1", {{opacity: 0}}, {T(54.28)});',
          f'      tl.set("#num .n2", {{opacity: 1}}, {T(54.28)});',
          f'      tl.to("#num .badge", {{rotationY: 0, duration: 0.15, ease: "power1.out"}}, {T(54.28)});',
          f'      tl.to("#num", {{opacity: 0, duration: 0.3}}, {e(59.90)-0.3:.3f});']

# B5 heartbeat line -> MASIH ADA IMAN (64.70-67.2)
ecg = "M0 60 L300 60 L330 60 L350 20 L372 110 L392 0 L412 84 L430 60 L460 60 L760 60"
a, b, h = beat("iman", 64.70, 67.20, f'''<div class="kw-big">MASIH ADA IMAN</div>
        <svg class="ecg" viewBox="0 0 760 120"><path d="{ecg}" fill="none" stroke="#F2C14E" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>''')
beats.append(h)
banim += [f'      tl.to("#iman .ecg path", {{attr: {{"stroke-dashoffset": 0.56}}, duration: {e(65.30)-e(64.70):.3f}, ease: "none"}}, {T(64.70)});',
          f'      tl.to("#iman .ecg path", {{attr: {{"stroke-dashoffset": 0}}, duration: 0.5, ease: "none"}}, {T(65.30)});',
          f'      tl.fromTo("#iman .ecg", {{scale: 1}}, {{scale: 1.06, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.out"}}, {e(65.30)+0.12:.3f});',
          f'      tl.fromTo("#iman .kw-big", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.28, ease: "back.out(2.2)"}}, {T(65.80)});',
          f'      tl.to("#iman", {{opacity: 0, duration: 0.3}}, {e(67.20)-0.3:.3f});']

# B6 call ripples from the top edge -> DIPANGGIL (78.14-83.0)
rip = "".join(f'<circle class="r{i}" cx="540" cy="-60" r="40" fill="none" stroke="#F2C14E" stroke-width="7"/>' for i in range(4))
a, b, h = beat("panggil", 78.14, 83.00, f'''<svg class="full rip" viewBox="0 0 1080 1920">{rip}</svg>
        <div class="kw-big">DIPANGGIL</div>''')
beats.append(h)
for i in range(4):
    t0 = e(78.14) + i * 0.75
    banim.append(f'      tl.fromTo("#panggil .r{i}", {{attr: {{r: 40}}, opacity: 0.85}}, {{attr: {{r: 760}}, opacity: 0, duration: 1.8, ease: "power1.out"}}, {t0:.3f});')
banim += [f'      tl.fromTo("#panggil .kw-big", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.28, ease: "back.out(2.2)"}}, {T(81.86)});',
          f'      tl.to("#panggil", {{opacity: 0, duration: 0.3}}, {e(83.00)-0.3:.3f});']

# B7 a line that frays and parts -> PUTUS HARAP, muted (103.85-107.3)
strands = "".join(f'<path class="fr" d="M0 {50+o} q {14+abs(o)} {o*0.6:.1f} {26+abs(o)*1.2:.1f} {o*1.6:.1f}" fill="none" stroke="#c9cdd4" stroke-width="4" stroke-linecap="round"/>' for o in (-12, -6, 0, 6, 12))
a, b, h = beat("putus", 103.85, 107.30, f'''<div class="kw-big muted">PUTUS HARAP</div>
        <svg class="rope" viewBox="0 0 900 100"><g class="lh"><line x1="0" y1="50" x2="450" y2="50" stroke="#0b1830" stroke-width="15" stroke-linecap="round" stroke-opacity="0.75"/><line x1="0" y1="50" x2="450" y2="50" stroke="#c9cdd4" stroke-width="8" stroke-linecap="round"/><g transform="translate(450 0)">{strands}</g></g>
          <g class="rh"><line x1="450" y1="50" x2="900" y2="50" stroke="#0b1830" stroke-width="15" stroke-linecap="round" stroke-opacity="0.75"/><line x1="450" y1="50" x2="900" y2="50" stroke="#c9cdd4" stroke-width="8" stroke-linecap="round"/><g transform="translate(450 0) scale(-1 1)">{strands}</g></g></svg>''')
beats.append(h)
banim += [f'      tl.fromTo("#putus .rope", {{opacity: 0}}, {{opacity: 1, duration: 0.25}}, {T(103.85)});',
          f'      tl.set("#putus .fr", {{opacity: 0}}, {T(103.85)});',
          f'      tl.to("#putus .fr", {{opacity: 1, duration: 0.1}}, {T(104.20)});',
          f'      tl.to("#putus .lh", {{x: -46, duration: 0.6, ease: "power2.out"}}, {T(104.20)});',
          f'      tl.to("#putus .rh", {{x: 46, duration: 0.6, ease: "power2.out"}}, {T(104.20)});',
          f'      tl.to("#putus .rope", {{opacity: 0.55, duration: 0.6}}, {e(104.20)+0.3:.3f});',
          f'      tl.fromTo("#putus .kw-big", {{opacity: 0, y: -10}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power1.out"}}, {T(104.20)});',
          f'      tl.to("#putus", {{opacity: 0, duration: 0.3}}, {e(107.30)-0.3:.3f});']

# B8 TAUBAT SEORANG PENDOSA -> LEBIH NIKMAT (112.26-118.9)
a, b, h = beat("nikmat", 112.26, 118.90, '''<div class="title"><span class="w0">TAUBAT</span> <span class="w1">SEORANG</span> <span class="w2">PENDOSA</span></div>
        <div class="kw-big">LEBIH NIKMAT</div>''')
beats.append(h)
for i, s in enumerate((112.26, 114.10, 114.54)):
    banim.append(f'      tl.fromTo("#nikmat .w{i}", {{opacity: 0, y: 12}}, {{opacity: 1, y: 0, duration: 0.25}}, {T(s)});')
banim += [f'      tl.fromTo("#nikmat .kw-big", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.2)"}}, {T(115.52)});',
          f'      tl.to("#nikmat", {{opacity: 0, duration: 0.4}}, {e(118.90)-0.4:.3f});']

page = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800;900&display=block" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      body {{ font-family: "Montserrat", sans-serif; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      /* full subtitles: bottom, over the shirt */
      .sub {{ position: absolute; left: 70px; right: 70px; top: 1470px; height: 150px; display: flex; align-items: flex-start; justify-content: center; z-index: 5; }}
      .sub-in {{ max-width: 940px; text-align: center; font-weight: 700; font-size: 46px; line-height: 1.22; color: #fff;
                 background: rgba(8,14,28,0.62); padding: 10px 26px 12px; border-radius: 18px; text-wrap: balance; }}
      .nw {{ white-space: nowrap; }}
      /* keyword band: top, over the sky */
      .kw {{ position: absolute; inset: 0; z-index: 6; pointer-events: none; }}
      .kw-big {{ position: absolute; left: 0; right: 0; top: 250px; text-align: center; font-weight: 900; font-size: 118px; line-height: 1; color: #fff;
                 letter-spacing: 1px; text-shadow: 6.0px 0.0px 0 #0b1830, 5.5px 2.3px 0 #0b1830, 4.2px 4.2px 0 #0b1830, 2.3px 5.5px 0 #0b1830, 0.0px 6.0px 0 #0b1830, -2.3px 5.5px 0 #0b1830, -4.2px 4.2px 0 #0b1830, -5.5px 2.3px 0 #0b1830, -6.0px 0.0px 0 #0b1830, -5.5px -2.3px 0 #0b1830, -4.2px -4.2px 0 #0b1830, -2.3px -5.5px 0 #0b1830, -0.0px -6.0px 0 #0b1830, 2.3px -5.5px 0 #0b1830, 4.2px -4.2px 0 #0b1830, 5.5px -2.3px 0 #0b1830, 0 10px 26px rgba(0,0,0,0.5); white-space: nowrap; }}
      .kw-big.muted {{ color: #c9cdd4; }}
      .full {{ position: absolute; inset: 0; width: 1080px; height: 1920px; }}
      #loc .pill {{ position: absolute; top: 170px; left: 70px; display: flex; align-items: center; gap: 14px; padding: 16px 30px 16px 22px; border-radius: 999px;
                    background: rgba(8,14,28,0.62); color: #fff; font-weight: 800; font-size: 46px; }}
      #loc .pill svg {{ width: 42px; height: 42px; }}
      #loc .pointer {{ position: absolute; top: 260px; left: 470px; width: 300px; height: 260px; filter: drop-shadow(0 2px 6px rgba(0,0,0,0.5)); }}
      #layak .reason {{ position: absolute; top: 150px; left: 0; right: 0; display: flex; justify-content: center; align-items: center; gap: 16px;
                        font-weight: 700; font-size: 54px; color: #fff; text-shadow: 4.0px 0.0px 0 #0b1830, 3.7px 1.5px 0 #0b1830, 2.8px 2.8px 0 #0b1830, 1.5px 3.7px 0 #0b1830, 0.0px 4.0px 0 #0b1830, -1.5px 3.7px 0 #0b1830, -2.8px 2.8px 0 #0b1830, -3.7px 1.5px 0 #0b1830, -4.0px 0.0px 0 #0b1830, -3.7px -1.5px 0 #0b1830, -2.8px -2.8px 0 #0b1830, -1.5px -3.7px 0 #0b1830, -0.0px -4.0px 0 #0b1830, 1.5px -3.7px 0 #0b1830, 2.8px -2.8px 0 #0b1830, 3.7px -1.5px 0 #0b1830; }}
      #layak .arw {{ display: inline-flex; width: 64px; height: 64px; border-radius: 50%; background: rgba(8,14,28,0.7); color: #ff8a7a; align-items: center; justify-content: center; }}
      #layak .arw svg {{ width: 40px; height: 40px; }}
      #layak .kw-big {{ top: 250px; }}
      #luas .kw-big {{ top: 272px; }}
      .badge {{ position: absolute; top: 190px; left: 470px; width: 140px; height: 140px; border-radius: 50%; background: rgba(8,14,28,0.72); border: 5px solid #F2C14E;
                display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 84px; color: #F2C14E; }}
      .badge span {{ position: absolute; }}
      #iman .kw-big {{ top: 190px; font-size: 104px; }}
      #iman .ecg {{ position: absolute; top: 320px; left: 160px; width: 760px; height: 120px; filter: drop-shadow(0 2px 6px rgba(0,0,0,0.5)); }}
      #panggil .kw-big {{ top: 260px; }}
      #panggil .rip {{ filter: drop-shadow(0 2px 5px rgba(11,24,48,0.7)); }}
      #putus .kw-big {{ top: 200px; font-size: 108px; }}
      #putus .rope {{ position: absolute; top: 340px; left: 90px; width: 900px; height: 100px; filter: drop-shadow(0 0 3px rgba(11,24,48,0.9)) drop-shadow(0 3px 6px rgba(0,0,0,0.5)); }}
      #nikmat .title {{ position: absolute; top: 160px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 56px; color: #fff; letter-spacing: 2px;
                        text-shadow: 4.0px 0.0px 0 #0b1830, 3.7px 1.5px 0 #0b1830, 2.8px 2.8px 0 #0b1830, 1.5px 3.7px 0 #0b1830, 0.0px 4.0px 0 #0b1830, -1.5px 3.7px 0 #0b1830, -2.8px 2.8px 0 #0b1830, -3.7px 1.5px 0 #0b1830, -4.0px 0.0px 0 #0b1830, -3.7px -1.5px 0 #0b1830, -2.8px -2.8px 0 #0b1830, -1.5px -3.7px 0 #0b1830, -0.0px -4.0px 0 #0b1830, 1.5px -3.7px 0 #0b1830, 2.8px -2.8px 0 #0b1830, 3.7px -1.5px 0 #0b1830; }}
      #nikmat .title span {{ display: inline-block; }}
      #nikmat .kw-big {{ top: 250px; color: #F2C14E; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.3f}" data-width="1080" data-height="1920">
{chr(10).join(vids)}
{chr(10).join(subs)}
{chr(10).join(beats)}
      <audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(anim)}
{chr(10).join(banim)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(OUT, "w").write(page)
print("total", TOTAL, "subs", len(SUBS), "beats", len(beats))
