"""Build the HyperFrames composition for "Isteriku" (9:16, 40 s).

Usage (from the project folder): python3 tools/build.py
Writes index.html, compositions/*.html and cues.json (shared timing for visuals + audio).
Edit SCENES (text, times, positions) here, then rebuild. All randomness is seeded.

Layout rule (HyperFrames vertical safe area on 1080x1920): every word sits inside
x 120-888 / y 288-1248, and x <= 780 below y 840 (TikTok action rail).
Text therefore lives in a left column; the photo sits beside it on the right.
"""
import json
import random
import re
import html

W, H = 1080, 1920
TOTAL = 40.0
VERSION = "v1"

ACCENT = "#e95632"
INK = "#22211f"
PAPER = "#e9dfc9"

# ---------------------------------------------------------------------------
# Torn-edge clip paths (deterministic)
# ---------------------------------------------------------------------------

def torn(seed, amp=1.1, step=2.2):
    rnd = random.Random(seed)
    n = int(100 / step)
    pts = [(i * 100 / n, rnd.uniform(0, amp)) for i in range(n + 1)]
    pts += [(100 - rnd.uniform(0, amp) * 0.6, i * 100 / n) for i in range(1, n + 1)]
    pts += [(100 - i * 100 / n, 100 - rnd.uniform(0, amp)) for i in range(1, n + 1)]
    pts += [(rnd.uniform(0, amp) * 0.6, 100 - i * 100 / n) for i in range(1, n)]
    return "polygon(" + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in pts) + ")"


def tape_clip(seed):
    rnd = random.Random(seed)
    top = [(i * 10, 0) for i in range(11)]
    right = [(100 - rnd.uniform(0, 6), i * 20) for i in range(6)]
    bot = [(100 - i * 10, 100) for i in range(11)]
    left = [(rnd.uniform(0, 6), 100 - i * 20) for i in range(6)]
    return "polygon(" + ",".join(f"{x:.1f}% {y:.1f}%" for x, y in top + right + bot + left) + ")"


# ---------------------------------------------------------------------------
# Text markup: [u:words] hand-drawn underline, [c:words] hand-drawn circle
# ---------------------------------------------------------------------------

SVG_U = ('<svg class="mk-svg" style="position:absolute;left:-3%;width:106%;bottom:-12px;height:20px;overflow:visible" '
         'viewBox="0 0 100 20" preserveAspectRatio="none"><path pathLength="1" stroke-width="5" '
         'd="M2 12 C 22 6, 45 16, 62 10 S 88 8, 98 11"/></svg>')
SVG_C = ('<svg class="mk-svg" style="position:absolute;left:-10%;width:120%;top:-14%;height:128%;overflow:visible" '
         'viewBox="0 0 100 50" preserveAspectRatio="none"><path pathLength="1" stroke-width="4" '
         'd="M60 4 C 30 1, 4 10, 4 26 C 4 44, 40 48, 66 45 C 92 42, 98 28, 94 16 C 90 6, 70 2, 44 6"/></svg>')


def words_html(text):
    return " ".join(f'<span class="w">{html.escape(w)}</span>' for w in text.split(" ") if w)


def markup(text, line_id):
    """Word spans for the stagger; marks are wrapped per word group with their SVG."""
    marks = []
    out = ""
    for p in re.split(r"(\[[uc]:[^\]]+\])", text):
        m = re.match(r"\[([uc]):([^\]]+)\]", p)
        if m:
            kind, inner = m.groups()
            mid = f"{line_id}-m{len(marks)}"
            marks.append((mid, kind))
            out += f'<span class="mk" id="{mid}">{words_html(inner)}{SVG_U if kind == "u" else SVG_C}</span>'
        elif p:
            lead = " " if p.startswith(" ") else ""
            trail = " " if p.endswith(" ") and p.strip() else ""
            out += lead + words_html(p.strip()) + trail
    return out.strip(), marks


# ---------------------------------------------------------------------------
# Scenes. Times are scene-local seconds; x/y/w/h in px on the 1080x1920 frame.
# ---------------------------------------------------------------------------
F1 = "assets/photos/foto1_selfie.jpg"   # selfie berdua (720x960)
F2 = "assets/photos/foto2_berdua.jpg"   # berdua, luar (768x1024)

SCENES = [
    dict(id="s1-hook", label="Scene 1 · Hook", start=0.0, dur=4.0, exit=3.55,
         photos=[dict(src=F1, x=560, y=380, w=470, h=640, rot=4, pos="50% 40%", zoom=1.0, t=0.0, seed=1, tapes=[(150, -22, -4)])],
         notes=[dict(x=94, y=720, w=540, slips=[
             dict(t=0.0, rot=-2, seed=21, lines=[
                 dict(cls="kicker", text="Dalam Bahasa Melayu, aku kata:"),
                 dict(cls="quote big", text="“Aku [u:rindu], nak jumpa.”")]),
         ])]),
    dict(id="s2-sastera", label="Scene 2 · Persoalan", start=4.0, dur=4.5, exit=4.05,
         strips=[dict(x=110, y=330, w=800, rot=-2, t=0.1, seed=31,
                      html='Dalam <span class="hl-swipe" id="s2-sastera-swipe">Sastera</span><br>Melayu, aku kata:')],
         photos=[dict(src=F2, x=330, y=700, w=470, h=600, rot=-3, pos="58% 55%", zoom=1.0, t=0.5, seed=2, tapes=[(160, -22, 3)])]),
    dict(id="s3-ubat", label="Scene 3 · Penerangan", start=8.5, dur=9.5, exit=9.05,
         photos=[dict(src=F1, x=590, y=560, w=430, h=560, rot=5, pos="48% 30%", zoom=1.3, t=0.1, seed=3, tapes=[(140, -22, -5)])],
         notes=[dict(x=94, y=440, w=540, slips=[
             dict(t=0.3, rot=-1.5, seed=22, lines=[dict(cls="quote", text="“Aku sudah cuba [u:segala ubat.]")]),
             dict(t=3.0, rot=1.2, seed=25, dx=14, lines=[dict(cls="quote", text="Aku cuba menyibukkan diri, tapi sibuk hanya buat aku [u:lupa sekejap.]")]),
         ])]),
    dict(id="s4-mimpi", label="Scene 4 · Contoh", start=18.0, dur=9.5, exit=9.05,
         photos=[dict(src=F2, x=585, y=640, w=440, h=580, rot=-4, pos="70% 40%", zoom=1.45, t=0.1, seed=4, tapes=[(140, -22, 5)])],
         notes=[dict(x=94, y=380, w=540, slips=[
             dict(t=0.3, rot=1.5, seed=23, lines=[dict(cls="quote", text="Aku cuba tidur, tapi [u:mimpi] pula yang mempertemukan kita.")]),
             dict(t=4.4, rot=-1.2, seed=26, dx=10, lines=[dict(cls="quote", text="Aku cuba menulis, tapi setiap bait berakhir dengan [c:namamu.]")]),
         ])]),
    dict(id="s5-temu", label="Scene 5 · Takeaway", start=27.5, dur=7.5, exit=7.1,
         photos=[dict(src=F1, x=640, y=340, w=370, h=460, rot=5, pos="50% 40%", zoom=1.1, t=0.1, seed=5, tapes=[(110, -22, 3)]),
                 dict(src=F2, x=615, y=780, w=400, h=500, rot=-4, pos="62% 50%", zoom=1.15, t=0.25, seed=6, tapes=[(125, -22, -5)])],
         notes=[dict(x=94, y=330, w=540, slips=[
             dict(t=0.3, rot=-1, seed=24, lines=[dict(cls="quote", text="Akhirnya aku sedar, tiada farmasi yang menjual [u:ubat untuk rindu.]")]),
             dict(t=3.2, rot=1.3, seed=27, dx=12, lines=[dict(cls="quote", text="Satu-satunya preskripsi yang Tuhan tulis untuk rindu ialah")]),
             dict(t=5.4, rot=-2.5, seed=28, dx=40, cls="finale-slip", lines=[dict(cls="quote finale", dt=0.0, text="[c:bertemu.”]")]),
         ])]),
    dict(id="s6-penutup", label="Scene 6 · Penutup", start=35.0, dur=5.0, exit=None,
         photos=[dict(src=F2, x=500, y=330, w=450, h=580, rot=5, pos="58% 55%", zoom=1.0, t=0.1, seed=7, tapes=[(150, -22, 6)]),
                 dict(src=F1, x=130, y=300, w=430, h=560, rot=-5, pos="50% 40%", zoom=1.0, t=0.25, seed=8, tapes=[(140, -22, -8)])],
         annos=[dict(x=125, y=920, rot=-3, t=0.75, text="Untuk isteriku.")],
         credits=dict(t=1.4, y=1100, lines=[
             "Diadaptasi ke Bahasa Melayu daripada tulisan Sastrawan Santai (2026)",
             "@mutawwifhazwan",
         ])),
]

# ---------------------------------------------------------------------------
# Shared scene CSS (written into every scene template, as the contract asks)
# ---------------------------------------------------------------------------
SCENE_CSS = f"""
      @font-face {{ font-family: "Inter Local"; font-weight: 600; src: url(assets/fonts/inter-latin-600-normal.woff2) format("woff2"); }}
      @font-face {{ font-family: "Inter Local"; font-weight: 800; src: url(assets/fonts/inter-latin-800-normal.woff2) format("woff2"); }}
      @font-face {{ font-family: "Inter Local"; font-weight: 900; src: url(assets/fonts/inter-latin-900-normal.woff2) format("woff2"); }}
      @font-face {{ font-family: "Lora"; font-style: italic; font-weight: 600; src: url(assets/fonts/lora-latin-600-italic.woff2) format("woff2"); }}
      @font-face {{ font-family: "Caveat"; font-weight: 700; src: url(assets/fonts/caveat-latin-700-normal.woff2) format("woff2"); }}
      #root {{ position: absolute; inset: 0; overflow: hidden; }}
      .layer {{ position: absolute; transform-origin: 50% 50%; }}
      .shadow {{ position: absolute; inset: 8px 6px 0 6px; box-shadow: 0 16px 34px rgba(70,45,20,0.30), 0 2px 5px rgba(70,45,20,0.22); }}
      .print {{ position: absolute; inset: 0; background: #f7f2e7; padding: 18px; }}
      .frame {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .frame img {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
      .tape {{ position: absolute; width: 150px; height: 46px; background: rgba(236,226,196,0.85); }}
      .col {{ position: absolute; }}
      .slip {{ position: relative; }}
      .slip + .slip {{ margin-top: 18px; }}
      .note-paper {{ position: relative; background: url(assets/paper_note.jpg) center / cover; padding: 36px 42px 40px; }}
      .ln {{ color: {INK}; }}
      .ln + .ln {{ margin-top: 26px; }}
      .kicker {{ font-family: "Inter Local"; font-weight: 800; font-size: 36px; line-height: 1.15; text-transform: uppercase; }}
      .quote {{ font-family: "Lora", serif; font-style: italic; font-weight: 600; font-size: 48px; line-height: 1.25; }}
      .quote.big {{ font-size: 76px; line-height: 1.12; }}
      .quote.finale {{ font-size: 86px; color: {ACCENT}; padding: 6px 0 4px 30px; }}
      .finale-slip {{ width: 500px; }}
      .w {{ display: inline-block; }}
      .mk {{ position: relative; display: inline-block; white-space: nowrap; }}
      .mk-svg path {{ opacity: 0; fill: none; stroke: {ACCENT}; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 1; }}
      .strip-paper {{ background: {INK}; padding: 40px 48px 44px; }}
      .headline {{ font-family: "Inter Local"; font-weight: 900; font-size: 80px; line-height: 1.06; letter-spacing: -1px; color: #f5efe2; }}
      .hl-swipe {{ --sw: 0%; display: inline-block; padding: 0 10px; margin-left: -4px;
                   background: linear-gradient({ACCENT}, {ACCENT}) left center / var(--sw) 100% no-repeat; }}
      .anno {{ font-family: "Caveat"; font-weight: 700; font-size: 112px; line-height: 1.1; color: {INK}; white-space: nowrap; }}
      .anno-text {{ display: inline-block; }}
      .credits {{ left: 125px; width: 650px; }}
      .cr-row {{ font-family: "Inter Local"; font-weight: 600; font-size: 30px; line-height: 1.3; color: #4a463f; }}
      .cr-row.cr1 {{ margin-top: 14px; font-weight: 800; font-size: 34px; color: {INK}; }}
"""


def scene_html(sc):
    sid = sc["id"]
    els, js, cues = [], [], []
    end = sc["exit"] or sc["dur"]
    T = lambda x: f"{x:.3f}"

    def enter(sel, rot, t, dy, drot, visible_at_zero=False):
        if visible_at_zero:  # frame 0 is the thumbnail: already on screen, short settle
            js.append(f'tl.fromTo("{sel}", {{opacity:1, y:18, rotation:{rot + drot * 0.3}}}, {{opacity:1, y:0, rotation:{rot}, duration:0.35, ease:"power3.out"}}, {T(t)});')
        else:
            js.append(f'tl.fromTo("{sel}", {{opacity:0, y:{dy}, rotation:{rot + drot}}}, {{opacity:1, y:0, rotation:{rot}, duration:0.34, ease:"power4.out"}}, {T(t)});')

    for i, ph in enumerate(sc.get("photos", [])):
        eid = f"{sid}-ph{i}"
        tapes = "".join(
            f'<div class="tape" style="left:{tx}px;top:{ty}px;rotate:{tr}deg;clip-path:{tape_clip(ph["seed"] * 10 + k)}"></div>'
            for k, (tx, ty, tr) in enumerate(ph.get("tapes", [])))
        els.append(
            f'<div class="layer photo" id="{eid}" style="left:{ph["x"]}px;top:{ph["y"]}px;width:{ph["w"]}px;height:{ph["h"]}px">'
            f'<div class="shadow"></div><div class="print" style="clip-path:{torn(ph["seed"], amp=1.4, step=2.5)}">'
            f'<div class="frame" data-layout-allow-overflow><img id="{eid}-img" src="{ph["src"]}" alt="" style="object-position:{ph["pos"]}"></div></div>{tapes}</div>')
        enter(f"#{eid}", ph["rot"], ph["t"], 150, -9, visible_at_zero=(sc["start"] == 0 and ph["t"] == 0))
        js.append(f'tl.fromTo("#{eid} .tape", {{opacity:0}}, {{opacity:1, duration:0.1, stagger:0.08}}, {T(ph["t"] + 0.3)});')
        # small depth: the picture inside the print drifts slower than the paper
        js.append(f'tl.fromTo("#{eid}-img", {{scale:{ph["zoom"]}, y:6}}, {{scale:{ph["zoom"] * 1.04:.3f}, y:-8, duration:{T(end - ph["t"])}, ease:"none"}}, {T(ph["t"])});')
        cues.append((ph["t"], "move", eid))

    for i, st in enumerate(sc.get("strips", [])):
        eid = f"{sid}-st{i}"
        els.append(f'<div class="layer strip" id="{eid}" style="left:{st["x"]}px;top:{st["y"]}px;width:{st["w"]}px">'
                   f'<div class="shadow"></div><div class="strip-paper" style="clip-path:{torn(st["seed"], amp=2.4, step=3)}">'
                   f'<div class="headline">{st["html"]}</div></div></div>')
        js.append(f'tl.fromTo("#{eid}", {{opacity:0, x:-160, rotation:{st["rot"] - 4}}}, {{opacity:1, x:0, rotation:{st["rot"]}, duration:0.36, ease:"power4.out"}}, {T(st["t"])});')
        js.append(f'tl.fromTo("#{sid}-swipe", {{"--sw":"0%"}}, {{"--sw":"100%", duration:0.32, ease:"power2.out"}}, {T(st["t"] + 0.5)});')
        cues += [(st["t"], "move", eid), (st["t"] + 0.5, "mark", eid + " swipe")]

    for i, nt in enumerate(sc.get("notes", [])):
        # a column of torn paper slips; each slip is pasted in on its own beat
        cid = f"{sid}-col{i}"
        slips_html = []
        for j, sl in enumerate(nt["slips"]):
            eid = f"{cid}-s{j}"
            at_zero = sc["start"] == 0 and sl["t"] == 0
            enter(f"#{eid}", sl["rot"], sl["t"], 90, 5, visible_at_zero=at_zero)
            cues.append((sl["t"], "move", eid))
            rows = []
            for k, ln in enumerate(sl["lines"]):
                lid = f"{eid}-l{k}"
                body, marks = markup(ln["text"], lid)
                rows.append(f'<p class="ln {ln["cls"]}" id="{lid}">{body}</p>')
                nwords = body.count('class="w"')
                lt = sl["t"] + ln.get("dt", 0.2)
                if not at_zero:
                    js.append(f'tl.fromTo("#{lid} .w", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.22, stagger:0.045, ease:"power2.out"}}, {T(lt)});')
                    cues.append((lt, "tick", lid))
                else:
                    lt = 0.0
                for mid, kind in marks:
                    mt = max(lt + nwords * 0.045 + 0.25, 0.45)
                    js.append(f'tl.fromTo("#{mid} path", {{strokeDashoffset:1, opacity:0}}, {{strokeDashoffset:0, opacity:1, duration:{0.5 if kind == "c" else 0.38}, ease:"power1.inOut"}}, {T(mt)});')
                    cues.append((mt, "mark", mid))
                    if "finale" in ln["cls"]:
                        js.append(f'tl.fromTo("#{mid}", {{scale:0.8}}, {{scale:1, duration:0.42, ease:"back.out(2)"}}, {T(lt)});')
                        cues.append((lt, "finale", mid))
            tape = (f'<div class="tape" style="left:{nt["w"] / 2 - 75 + (j % 2) * 120:.0f}px;top:-22px;rotate:{-sl["rot"] * 2}deg;'
                    f'clip-path:{tape_clip(sl["seed"])}"></div>') if j == 0 or sl.get("tape") else ""
            slips_html.append(f'<div class="layer slip{" " + sl["cls"] if sl.get("cls") else ""}" id="{eid}" style="margin-left:{sl.get("dx", 0)}px">'
                              f'<div class="shadow"></div><div class="note-paper" style="clip-path:{torn(sl["seed"], amp=1.2, step=2)}">{"".join(rows)}</div>{tape}</div>')
        els.append(f'<div class="col" id="{cid}" style="left:{nt["x"]}px;top:{nt["y"]}px;width:{nt["w"]}px">{"".join(slips_html)}</div>')
        js.append(f'tl.fromTo("#{cid}", {{y:0}}, {{y:-12, duration:{T(end - 0.4)}, ease:"none"}}, 0.4);')

    for i, an in enumerate(sc.get("annos", [])):
        eid = f"{sid}-an{i}"
        els.append(f'<div class="layer anno" id="{eid}" style="left:{an["x"]}px;top:{an["y"]}px"><span class="anno-text">{html.escape(an["text"])}</span></div>')
        js.append(f'tl.fromTo("#{eid}", {{opacity:0, rotation:{an["rot"]}}}, {{opacity:1, rotation:{an["rot"]}, duration:0.05}}, {T(an["t"])});')
        js.append(f'tl.fromTo("#{eid} .anno-text", {{clipPath:"inset(-20% 100% -20% 0)"}}, {{clipPath:"inset(-20% 0% -20% 0)", duration:0.8, ease:"power1.inOut"}}, {T(an["t"])});')
        cues.append((an["t"], "mark", eid))

    if sc.get("credits"):
        cr = sc["credits"]
        eid = f"{sid}-cr"
        rows = "".join(f'<div class="cr-row cr{k}">{html.escape(t)}</div>' for k, t in enumerate(cr["lines"]))
        els.append(f'<div class="layer credits" id="{eid}" style="top:{cr["y"]}px">{rows}</div>')
        js.append(f'tl.fromTo("#{eid} .cr-row", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:0.3, stagger:0.25, ease:"power2.out"}}, {T(cr["t"])});')
        cues.append((cr["t"], "tick", eid))

    if sc["exit"]:
        js.append(f'tl.to("#{sid}-stage .layer", {{x:(i) => (i % 2 ? 1 : -1) * 1250, rotation:(i) => (i % 2 ? 10 : -10), '
                  f'duration:0.34, stagger:0.06, ease:"power3.in"}}, {T(sc["exit"])});')
        cues.append((sc["exit"], "whoosh", sid + " exit"))

    doc = f"""<template id="{sid}-template">
  <style>{SCENE_CSS}  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-duration="{sc['dur']}">
    <div id="{sid}-stage">
      {chr(10).join('      ' + e for e in els).lstrip()}
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join('      ' + j for j in js).lstrip()}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""
    return doc, [(round(sc["start"] + t, 3), k, n) for t, k, n in cues]


PAPER_BG = f"""<template id="paper-bg-template">
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {PAPER}; }}
    #paper-bg-sheet {{ position: absolute; left: -20px; top: -30px; width: {W + 40}px; height: {H + 60}px;
                       background: url(assets/paper_bg.jpg) center / cover; }}
  </style>
  <div id="root" data-composition-id="paper-bg" data-width="{W}" data-height="{H}" data-duration="{TOTAL}">
    <div id="paper-bg-sheet" data-layout-allow-overflow></div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      // background paper: very small depth drift for the whole piece
      tl.fromTo("#paper-bg-sheet", {{ x: 0, y: 0 }}, {{ x: -12, y: -20, duration: {TOTAL}, ease: "none" }}, 0);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["paper-bg"] = tl;
    }})();
  </script>
</template>
"""


def build():
    cues = []
    hosts = [f'<div id="paper-bg" class="clip" data-composition-id="paper-bg" data-composition-src="compositions/paper-bg.html" '
             f'data-start="0" data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>']
    with open("compositions/paper-bg.html", "w") as f:
        f.write(PAPER_BG)
    for sc in SCENES:
        doc, c = scene_html(sc)
        with open(f"compositions/{sc['id']}.html", "w") as f:
            f.write(doc)
        cues += c
        hosts.append(f'<div id="{sc["id"]}" class="clip" data-composition-id="{sc["id"]}" data-composition-src="compositions/{sc["id"]}.html" '
                     f'data-start="{sc["start"]}" data-duration="{sc["dur"]}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}" style="z-index:2"></div>')
    cues.sort()
    index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Isteriku — Rindu ({VERSION})</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {PAPER}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      {chr(10).join('      ' + h for h in hosts).lstrip()}
      <audio id="soundtrack" src="assets/audio/soundtrack.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    with open("index.html", "w") as f:
        f.write(index)
    with open("cues.json", "w") as f:
        json.dump({"total": TOTAL, "version": VERSION,
                   "scenes": [{"id": s["id"], "label": s["label"], "start": s["start"], "dur": s["dur"]} for s in SCENES],
                   "cues": [{"t": t, "kind": k, "what": n} for t, k, n in cues]}, f, indent=1)
    print(f"built {len(SCENES)} scenes, {len(cues)} cues")


if __name__ == "__main__":
    build()
